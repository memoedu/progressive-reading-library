"""Build portable reading lists from the article records written by the shared library."""
import json
import os
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path, PurePosixPath
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / '分类'
PAGE = 100


def label(value):
    return ' '.join(str(value).split()).replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]').replace('<', '&lt;').replace('>', '&gt;')


@cache
def checked(target):
    target = ROOT / target
    if not target.resolve().is_relative_to(ROOT) or not target.is_file():
        raise ValueError('分类目标不存在 ' + str(target))
    return target


def link(text, target, folder):
    target = checked(target)
    return '[' + label(text) + '](' + quote(Path(os.path.relpath(target, folder)).as_posix(), safe='/') + ')'


def source_types(record):
    hostname = (urlsplit(record['url']).hostname or '').lower()
    parts = PurePosixPath(record['original']['path']).parts
    if hostname in ('www.bilibili.com', 'bilibili.com', 'www.youtube.com', 'youtube.com', 'youtu.be'):
        primary = '视频转写'
    elif hostname.endswith('.zhihu.com') or hostname == 'mp.weixin.qq.com':
        primary = '社交平台文章'
    elif hostname == 'api.github.com' and '/git/blobs/' in record['url']:
        primary = '本地文档'
    elif 'website_snapshot' in record.get('source_kinds', []) or '整站' in parts:
        primary = '网站页面'
    else:
        primary = '网页文章'
    kinds = [primary]
    if '订阅' in parts:
        kinds.append('订阅来源')
    if any(p in ('cs-plan-full', 'csdiy-full', '课程', '讲义') for p in parts):
        kinds.append('课程与讲义')
    return kinds


def editions(record):
    rows = [('原稿', record['original'])]
    rows.extend(('原稿', row) for row in record.get('original_revisions', []))
    rows.extend(('加工稿', row) for row in record.get('reading_files', []))
    names = {'translation':'译文','reading_guide':'导读'}
    rows.extend((names[row['kind']], row) for row in record.get('versions', []) if row['kind'] in names)
    return list(dict.fromkeys((kind, row['path']) for kind, row in rows))


def build_collections():
    folder = CATALOG / '课程与网站'
    folder.mkdir(parents=True, exist_ok=True)
    records = [json.loads(p.read_text(encoding='utf-8')) for p in (ROOT/'index/collections').glob('*.json')]
    rows = ['# 完整课程与网站', '', '从课程目录可以逐章打开原稿、加工稿以及随课的文件。', '']
    for kind, heading in [('course', '课程讲义'), ('website', '整站资料')]:
        rows.extend(['## '+heading, ''])
        for record in sorted((r for r in records if r['kind'] == kind), key=lambda r: r['title'].casefold()):
            editions = record['editions']
            current = next((e for e in reversed(editions) if e['stage'] == 'complete'), editions[-1])
            manifest = json.loads(checked(current['index']).read_text(encoding='utf-8'))
            provider = manifest.get('provider')
            title = f"{provider} · {record['title']}" if provider and provider != record['title'] else record['title']
            rows.append('- '+link(title, current['path'], folder)+f" · {current['lessons']} 个章节或页面，{current['files']:,} 个文件")
            counts = Counter(f['role'] for f in manifest['files'])
            media = [f'{counts[role]} 项{role}' for role in ('附件','视频','播放版','字幕','讲义插图','附件加工稿','配套资料') if counts[role]]
            if media:
                rows.append('  - '+'、'.join(media))
            gaps = manifest['gaps']
            if gaps:
                missing = sum(g['reason'] == 'missing_file' for g in gaps)
                if missing:
                    rows.append(f'  - 有 {missing} 项已登记文件待补')
                if len(gaps) > missing:
                    rows.append(f'  - 原始资料中有 {len(gaps)-missing} 项引用未收录原件，详见目录')
            for earlier in reversed(editions):
                if earlier['id'] != current['id']:
                    rows.append('  - '+link('其他版本 · '+('原稿' if earlier['stage']=='source' else '加工稿')+
                        f"（{earlier['files']:,} 个文件）", earlier['path'], folder))
        rows.append('')
    target = folder/'README.md'
    target.write_text('\n'.join(rows).rstrip()+'\n', encoding='utf-8', newline='\n')
    return len(records), target


def build():
    groups = defaultdict(list)
    articles = 0
    for index in sorted((ROOT/'index/articles').glob('*.json')):
        record = json.loads(index.read_text(encoding='utf-8-sig'))
        title = record.get('title') or record['url']
        domain = urlsplit(record['url']).hostname or ''
        versions = editions(record)
        for category in source_types(record):
            groups['按来源', category].append((domain,title,versions,index))
        for edition in dict.fromkeys(kind for kind, _ in versions):
            groups['按稿件', edition].append((domain,title,[(kind,p) for kind,p in versions if kind == edition],index))
        articles += 1
    summary = ['# 阅读资料分类', '', f'按来源或稿件类型查找 {articles:,} 条来源记录。同一文章的不同版本列在一起。', '']
    collection_count, collection_page = build_collections()
    summary.extend([link('完整课程与网站',collection_page,CATALOG)+f'（{collection_count} 套，含附件）', ''])
    for axis in ('按来源','按稿件'):
        summary.extend(['## '+axis,''])
        for (group,category), records in sorted(groups.items()):
            if group != axis:
                continue
            folder = CATALOG/axis/category
            folder.mkdir(parents=True, exist_ok=True)
            records.sort(key=lambda r: (r[0],r[1].casefold(),r[3].name))
            pages = (len(records)+PAGE-1)//PAGE
            files = ['README.md', *[f'{p}.md' for p in range(2,pages+1)]]
            for number, name in enumerate(files):
                lines = ['# '+category,'',f'第 {number+1} / {pages} 页，共 {len(records):,} 条来源记录。','']
                if number:
                    lines.extend(['[上一页]('+files[number-1]+')',''])
                if number+1 < pages:
                    lines.extend(['[下一页]('+files[number+1]+')',''])
                current = None
                for domain,title,variants,index in records[number*PAGE:(number+1)*PAGE]:
                    if domain != current:
                        lines.extend(['','## '+domain,''])
                        current = domain
                    references = [link(kind, target, folder) for kind,target in variants]
                    lines.append('- '+label(title)+' · '+' · '.join(references))
                (folder/name).write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
            summary.append('- '+link(category,folder/'README.md',CATALOG)+f'（{len(records):,}）')
        summary.append('')
    (CATALOG/'README.md').write_text('\n'.join(summary).rstrip()+'\n',encoding='utf-8',newline='\n')
    print(f'{articles} sources, {len(groups)} categories')


if __name__ == '__main__':
    build()

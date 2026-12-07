"""Rebuild the public catalogue and verify the files named by updated records."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import build_catalog

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])

def verify_records(root, base):
    changed = {os.fsdecode(p) for p in git(root, "diff", "--name-only", "--no-renames", "-z", base, "HEAD").split(b"\0") if p}
    indexes = {p for p in changed if p.startswith(("index/articles/", "index/collections/")) and (root / p).is_file()}
    if any(not p.startswith(("index/", ".github/", "tools/", "分类/")) for p in changed):
        indexes.update(p.relative_to(root).as_posix() for p in (root/"index/articles").glob("*.json"))
    for name in sorted(indexes):
        index = root / name
        if index.suffix != ".json":
            raise ValueError("Unexpected index file: " + str(index.relative_to(root)))
        row = json.loads(index.read_text(encoding="utf-8-sig"))
        if index.parent.name == "articles":
            url = row["url"]
            if hashlib.sha256(url.encode()).hexdigest() != index.stem:
                raise ValueError("Article key differs from source URL: " + index.name)
            for item in [row["original"], *row.get("original_revisions", []), *row.get("reading_files", []), *row.get("versions", [])]:
                if name not in changed and item["path"] not in changed:
                    continue
                path = build_catalog.checked(item["path"])
                with path.open("rb") as f:
                    checksum = hashlib.file_digest(f, "sha256").hexdigest()
                if checksum != item["sha256"]:
                    raise ValueError("Article file differs from its recorded digest: " + str(path.relative_to(root)))
        elif not row.get("editions"):
            raise ValueError("Missing collection editions: " + index.name)

def render(root, base, write=False):
    root = root.resolve()
    tracked = git(root, "ls-files", "--stage", "-z").split(b"\0")
    if any(row.startswith((b"120000 ", b"160000 ")) for row in tracked):
        raise ValueError("The reading archive accepts ordinary files and directories")
    target = root / "分类"
    build_catalog.ROOT = root
    build_catalog.checked.cache_clear()
    verify_records(root, base)
    with tempfile.TemporaryDirectory(dir=root, prefix=".reading-catalog-") as scratch:
        generated = Path(scratch)
        build_catalog.CATALOG = generated
        build_catalog.build()
        before = {p.relative_to(target): p for p in target.rglob("*.md")}
        after = {p.relative_to(generated): p for p in generated.rglob("*.md")}
        changed = sorted(path for path in before.keys() | after.keys()
                         if path not in before or path not in after or before[path].read_bytes() != after[path].read_bytes())
        if changed and not write:
            raise ValueError("Regenerate the catalogue with tools/check_catalog.py --write (" + str(len(changed)) + " pages)")
        for path in changed:
            dest = target / path
            if path in after:
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(after[path], dest)
            else:
                dest.unlink()
    print(f"{len(after)} catalogue pages checked, {len(changed)} updated")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base", default="origin/main")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    render(args.root, args.base, args.write)

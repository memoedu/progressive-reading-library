# Flyweight

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Structural patterns

###### Flyweight

          - **[Flyweight](https://hyperskill.org/learn/step/19999)** 是一个 structural design pattern，它帮助 reduce memory consumption。当你的 application 使用大量 similar objects，而这些 objects 的共享 [immutable](https://hyperskill.org/learn/step/19999) state 可以被 moved 到一个 separate object 时，它会很有用。

          - City map application

            - 让我们想象一下，我们正在编写一个程序，它显示一张 city map，上面有不同 icons，比如 cafes、bus stops 等等。我们将使用 [Swing GUI framework](https://docs.oracle.com/javase/tutorial/uiswing/TOC.html)，但你不需要了解 Swing 就能跟上这个主题，因为所有代码都会是 self-explanatory 的。让我们创建一个表示这样一个 icon 的 class：

            - 
              ~~~
              import javax.swing.*;
              import java.awt.*;
              
              class MapIcon {
                  private int xPos;
                  private int yPos;
                  private final ImageIcon icon;
              
                  public MapIcon(int xPos, int yPos, String src) {
                      this.xPos = xPos;
                      this.yPos = yPos;
                      this.icon = new ImageIcon(src);
                  }
              
                  public void draw(Component c, Graphics g) {
                      icon.paintIcon(c, g, xPos, yPos);
                  }
              }
              ~~~
              

            - 它存储 coordinates 和一个 `ImageIcon`，并有一个绘制自身的方法。之后，让我们创建一个简单的 class，用来显示 city map 的一个片段，上面随机散布着一堆 cafe icons：

            - 
              ~~~
              import javax.swing.*;
              import java.awt.*;
              import java.util.ArrayList;
              import java.util.List;
              import java.util.Random;
              
              class MapFrame extends JFrame {
                  private final String bgSrc = "src/main/resources/map.png";
                  private final String cafeSrc = "src/main/resources/cafe.png";
              
                  private final List<MapIcon> mapIcons = new ArrayList<>();
                  private ImageIcon background;
              
                  public MapFrame() {
                      super("City map");
                      setDefaultCloseOperation(EXIT_ON_CLOSE);
                      setSize(800, 800);
                      setLocationRelativeTo(null);
                      setLayout(null);
              
                      initMap();
                      setVisible(true);
                  }
              
                  @Override
                  public void paint(Graphics g) {
                      background.paintIcon(this, g, 0, 0);
                      for (MapIcon mapIcon : mapIcons) {
                          mapIcon.draw(this, g);
                      }
                  }
                  
                  private void initMap() {
                      background = new ImageIcon(bgSrc);
                      loadIcons(50, cafeSrc);
                  }
              
                  private void loadIcons(int number, String src) {
                      Random random = new Random();
                      for (int i = 0; i < number; i++) {
                          int xPos = random.nextInt(getWidth());
                          int yPos = random.nextInt(getHeight());
                          MapIcon mapIcon = new MapIcon(xPos, yPos, src);
                          mapIcons.add(mapIcon);
                      }
                  }
              }
              ~~~
              

            - 现在让我们运行这个 app。

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) {
                      new MapFrame();
                  }
              }
              ~~~
              

            - 这就是我们将看到的：

            - ![](../../media/7c3e41c8f3459789c096d78af3433b4eee3c230ef0453b9041a64ab33f559b03.png)

            - 我们的 app 正在运行，但仍有一些我们可能想修复的问题。

          - Memory footprint

            - 它不是最好看的 navigation app，但它很好地说明了我们的任务。你可能已经注意到这段代码中的一个问题。每次我们创建一个 icon 时，都会为 images 分配内存，尽管 image file 在所有 icon 中都是相同的。如果 map 更大，并且我们有很多 icons 要加载，application 会消耗大量内存。如果我们能找到一种避免它的方法，那就理想了。

            - 在我们开始任何 memory usage optimization 之前，让我们看看这个 class，弄清楚 `MapIcon` object 的内部状态中哪些部分是 immutable 的、可以在所有这样的 objects 之间共享，以及哪些部分的状态是每个单独 object 特有的。

            - Screen coordinates 是每个 `MapIcon` 特有的，并且可能会改变，例如，如果我们给 application 添加 zoom feature。icon image 及其 size 是相同的，可以在所有 similar objects 之间共享。object state 中这样 immutable 的部分被称为该 object 的 **intrinsic state**。object state 中其他可以从外部改变的部分被称为它的 **extrinsic state**。

            - 这意味着我们可以通过将 intrinsic state 移到一个 separate object 中来 reduce memory consumption。它会被 cached，并在需要时在其他 objects 之间共享。这可以通过使用 Flyweight design pattern 来实现。让我们详细看看它是如何工作的。

          - Pattern diagram

            - ![](../../media/cc841dab8ec3683f8f3f5990959ec005b68a70544fabab5e8610825d83ab27a5.png)

            - 正如你在上面的 diagram 中看到的，Flyweight pattern 包含以下 components：

              - **Flyweight** interface，它可以有方法将 extrinsic state 传递给 Flyweight objects。

              - **ConcreteFlyweight** object，它实现 Flyweight interface，并且可以有一个 intrinsic state，该 state 是 immutable 的，且不依赖于 external context。

              - **FlyweightFactory**，它创建并管理 Flyweight objects。当 **Client** 请求一个 Flyweight object 时，FlyweightFactory 要么提供一个现有的 object，要么按需创建它。

              - **Client** 存储对一个 Flyweight object 及其 extrinsic state 的引用。

            - 它完美地遵循 SOLID principles。

            -  This diagram suggests that Flyweight objects are created **lazily** (on demand). This allows for saving more memory because only requested objects are created but results in higher latency. However, you can trade some memory for less latency by creating all the Flyweight objects **eagerly** during the initizlization of the factory. 

          - Pattern implementation

            - 我们已经定义了 `MapIcon` 的 extrinsic 和 intrinsic states。现在我们将使用 Flyweight pattern 重构我们的 application。首先，我们定义 `MapIconImage` interface，其中有一个方法用于将 extrinsic state 传递给 Flyweight objects：

            - 
              ~~~
              interface MapIconImage {
                  void draw(Component c, Graphics g, int xPos, int yPos);
              }
              ~~~
              

            - 接下来，我们创建几个将实现 `MapIconImage` interface 的 classes：

            - 
              ~~~
              // a simple icon
              class MapIconImageSimple implements MapIconImage {
                  private final ImageIcon icon;
              
                  public MapIconImageSimple(String src) {
                      this.icon = new ImageIcon(src);
                  }
              
                  @Override
                  public void draw(Component c, Graphics g, int xPos, int yPos) {
                      icon.paintIcon(c, g, xPos, yPos);
                  }
              }
              
              // a bigger icon with a border around its edge
              class MapIconImageHighlighted implements MapIconImage {
                  private final int size = 64;
                  private final ImageIcon icon;
              
                  public MapIconImageHighlighted(String src) {
                      ImageIcon original = new ImageIcon(src);
                      Image scaled = original.getImage()
                              .getScaledInstance(size, size, Image.SCALE_SMOOTH);
                      this.icon = new ImageIcon(scaled);
                  }
              
                  @Override
                  public void draw(Component c, Graphics g, int xPos, int yPos) {
                      g.setColor(Color.CYAN);
                      g.fillOval(xPos, yPos, size, size);
                      icon.paintIcon(c, g, xPos, yPos);
                  }
              }
              ~~~
              

            - 接下来，我们修改 `MapIcon` class 以反映我们目前所做的更改：

            - 
              ~~~
              class MapIcon {
                  private int xPos;
                  private int yPos;
                  private final MapIconImage mapIconImage;
              
                  public MapIcon(int xPos, int yPos, MapIconImage mapIconImage) {
                      this.xPos = xPos;
                      this.yPos = yPos;
                      this.mapIconImage = mapIconImage;
                  }
              
                  public void draw(Component c, Graphics g) {
                      mapIconImage.draw(c, g, xPos, yPos);
                  }
              }
              ~~~
              

            - 最后一个 component 将是 `MapIconImageFactory`：

            - 
              ~~~
              import java.util.HashMap;
              import java.util.Map;
              
              enum MapIconType { SIMPLE, HIGHLIGHTED }
              
              class MapIconImageFactory {
                  private final Map<MapIconType, MapIconImage> mapIconImages = new HashMap<>();
              
                  public MapIconImage getMapIconImage(MapIconType type, String src) {
                      MapIconImage mapIconImage = mapIconImages.get(type);
                      if (mapIconImage == null) {
                          mapIconImage = switch (type) {
                              case SIMPLE -> new MapIconImageSimple(src);
                              case HIGHLIGHTED -> new MapIconImageHighlighted(src);
                          };
                          mapIconImages.put(type, mapIconImage);
                      }
                      return mapIconImage;
                  }
              }
              ~~~
              

            - 最后，我们通过添加 `MapIconImageFactory` field 并相应地更改 `initMap()` 和 `loadIcons()` methods 来更新我们的 `MapFrame` class：

            - 
              ~~~
              class MapFrame extends JFrame {
                  // other fields
              
                  private final MapIconImageFactory factory = new MapIconImageFactory();
              
                  // constructor and paint method
                  
                  private void initMap() {
                      background = new ImageIcon(bgSrc);
                      loadIcons(50, MapIconType.SIMPLE);
                      loadIcons(25, MapIconType.HIGHLIGHTED);
                  }
              
                  private void loadIcons(int number, MapIconType type) {
                      Random random = new Random();
                      for (int i = 0; i < number; i++) {
                          int xPos = random.nextInt(getWidth());
                          int yPos = random.nextInt(getHeight());
                          MapIconImage mapIconImage = factory.getMapIconImage(type, cafeSrc);
                          MapIcon mapIcon = new MapIcon(xPos, yPos, mapIconImage);
                          mapIcons.add(mapIcon);
                      }
                  }
              }
              ~~~
              

            - 如果我们再次运行这个 application，就会得到这样的结果：

            - ![](../../media/05b52b1ff9220a045083dbb4507d6053a914add18eb1b2a515fdabc8430877bf.png)

            - 这个 application 运行正常，而且，尽管我们添加了更多 icons，它具有更小的 [memory footprint](https://hyperskill.org/learn/step/19999)。使用这个 pattern 我们能节省多少 memory？这取决于 icon image 的大小和 icons 的数量。icon image 越大，map 上的 icons 越多，节省就越高。请记住，只有 profiling 才能给出可靠的答案。鉴于这个 pattern 引入了新的 classes 并使代码更复杂，如果潜在的内存节省很低，它可能无效。

          - Conclusion

            - Flyweight 是一种 structural pattern，其主要目标是通过 caching 和 sharing 一些数据来优化 memory usage。当 application 操作大量具有 big memory footprint 的 objects，并且此类 objects 的 state 的主要部分可以移动到一个单独的 class 并共享时，这个 pattern 很有用。然而，这个 pattern 使代码更复杂，因此并非每个 application 都会从中受益。

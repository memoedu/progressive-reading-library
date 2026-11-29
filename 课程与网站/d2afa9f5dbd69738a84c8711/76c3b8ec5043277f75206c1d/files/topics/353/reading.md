# Observer

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Behavioral patterns

###### Observer

          - 当你在 YouTube 上发布新视频、在 Facebook 上更新你的 profile info 或在 Instagram 上分享照片时，所有这些信息都会被自动发送给你的 subscribers 和 friends。这意味着一个 [observable](https://hyperskill.org/learn/step/5519) state 被改变，并且这些 observers 被通知。如果你订阅一个 mailing list，你就会从 observable domain 收到关于 new goods 和 stocks 的消息。

          - Observer

            - 这个 [**observer pattern**](https://hyperskill.org/learn/step/5519) 与 [behavioral patterns](https://hyperskill.org/learn/step/5519) 相关。它被用来定义 publisher-subscriber dependencies 和 subscription mechanism，以便当一个 object 改变它的 state 时，所有它的 dependents 都被通知并自动更新。

            - 这个 observer 就一个已经发生的 event 或它 state 中的变化通知所有 interested parties。在许多情况下，observer pattern 被用来构建 low coupling——通过破坏某个 event 的 initiator 与其 handlers 的连接来降低一个 class 与其 dependencies 的 coherence。

            - 这个 observer pattern 具有以下 components：

              - Observable

              - Concrete Observable

              - Observer

              - Concrete Observer

            - ![](../../media/1c074b83b9fbefc22c5629dd3378f8cff94b401fdab02549843cbbdc430df839.png)

            - 这四个 components 执行不同的 functions：

              - Observable subscribes observers、removes 它们，并 notifies 它们关于这些 changes；

              - Concrete Observable implements Observable operations 并描述一些 states；

              - Observer subscribes to Observable 并 listens to 它的 notification；

              - Concrete Observer implements Observer interface 并对 updating（Observable notification）reacts。

            - JDK 中的 observer pattern 可在 `java.util.Observer` 和 `java.util.EventListener` 中使用。

          - Practice example

            - YouTube 是 Observer pattern 的一个很好的演示。我们有一个 YouTube channel（Observable）及其 subscribers（Observers）。当一个新 video 被发布时，每个 subscriber 都会被通知。

            - 这个 Observable interface 描述了 add、remove 和 notify 这些 observers 的 operation：

            - 
              ~~~
              public interface Observable {
                  void addObserver(Observer observer);
                  void removeObserver(Observer observer);
                  void notifyObservers();
              }
              ~~~
              

            - YouTubeChannel 是 Observable interface 的具体实现，带有一个 observers 列表。Generic <Observer> 在 objects 之间提供 low coupling：

            - 
              ~~~
              public class YoutubeChannel implements Observable {
                  private ArrayList<Observer> observers = new ArrayList<>();
              
                  @Override
                  public void addObserver(Observer observer) {
                      observers.add(observer);
                  } 
              
                  @Override
                  public void removeObserver(Observer observer) {
                      observers.remove(observer);
                  }
              
                  public void releaseNewVideo(String video) {
                      System.out.println("Release new video : " + video);
                      notifyObservers();
                  }
              
                  @Override
                  public void notifyObservers() {
                      for(Observer observer: observers) {
                          observer.update();
                      }
                  }
              }
              ~~~
              

            - Observer interface 在 Observable 向其 observers 发出 notifications 时 updates action：

            - 
              ~~~
              public interface Observer {
                  void update(); 
              }
              ~~~
              

            - Youtube Subscriber (Concrete Observer) 会收到关于该 channel 上一个 new video 的 notification：

            - 
              ~~~
              public class YoutubeSubscriber implements Observer {
              
                  private Observable observable;
                  
                  public YoutubeSubscriber(Observable observable) {
                      this.observable = observable;
                  }
              
                  @Override
                  public void update() {
                      System.out.println("New video on channel!");
                  } 
              }
              
              ~~~
              

            - 这里是 Observer pattern 的一个 demo：

            - 
              ~~~
              public class Main {
                  public static void main(String[] args) {
                      YoutubeChannel youtubeChannel = new YoutubeChannel();
                      YoutubeSubscriber subscriberA = new YoutubeSubscriber(youtubeChannel);
                      YoutubeSubscriber subscriberB = new YoutubeSubscriber(youtubeChannel);
                      YoutubeSubscriber subscriberC = new YoutubeSubscriber(youtubeChannel);
                      youtubeChannel.addObserver(subscriberA);
                      youtubeChannel.addObserver(subscriberB);
                      youtubeChannel.addObserver(subscriberC);
                      youtubeChannel.releaseNewVideo("Design Patterns : Factory Method");
                      youtubeChannel.releaseNewVideo("Design Patterns : Proxy");
                      youtubeChannel.releaseNewVideo("Design Patterns : Visitor");
                  }
              }
              ~~~
              

          - Conclusion

            - observer pattern 适用于以下情况：

              - 当改变一个 component 会影响到其他 objects 时；

              - 当存在 subscriber-publisher dependencies 时；

              - 当你需要在 components 之间保持 low coupling 时。

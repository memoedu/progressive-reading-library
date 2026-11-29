# Facade

## Computer science

### Programming languages

#### Java

##### Code organization

###### Design patterns

###### Structural patterns

###### Facade

          - 想象你有一个 complex system，它带有大量不同的 subsystems。为了开始使用你的 system，你每天都会 activate 所有 subsystems。如果你有某种 controller，上面有一个 big red button，能为你 do 这个 algorithm，那岂不是很棒？嗯，这正是 **Facade** structural pattern 所讲的内容。

          - 这个 Facade pattern

            - **Facade** 为你作为 client 提供一组 subsystem interfaces 的 unified interface，并使使用 main system 更容易。想想一辆车：当你插入钥匙并 start 它时，有一些 subsystems 应该被 activated——engine、heated seats 和你的 stereo system。当你到达目的地时，你 turn off 车，从而 turn off engine、heated seats 和 stereo。

            - 下图展示了使用 Facade 时 entities 之间的关系：

            - ![](../../media/23a5fc5311ecf72101c5eea43a37622fcfe5e404ff102f0e19b61d6311c9f972.png)

          - 示例：CarFacade

            - 这个 pattern 相当容易 implement，而且很可能你已经在你的 projects 中做过它。

            - 首先，我们应该定义我们的 subsystems：`Engine`*、*`StereoSystem`*和*`HeatedSeats`。

            - 
              ~~~
              class Engine {
                  private String description;
              
                  Engine() {
                      this.description = "Engine";
                  }
              
                  void on() {
                      System.out.println(description + " is on");
                  }
              
                  void off() {
                      System.out.println(description + " is off");
                  }
              }
              ~~~
              

            - engine subsystem 可以简单地 turned on 和 turned off。我们不想让它变复杂，所以我们一般遵循 *KISS* rule。

            - 
              ~~~
              class HeatedSeats {
                  private String description;
                  private int heatLevel;
              
                  HeatedSeats() {
                      this.description = "HeatedSeats System";
                  }
              
                  void on() {
                      heatLevel = 1;
                      System.out.println(description + " is on");
                  }
              
                  void off() {
                      heatLevel = 0;
                      System.out.println(description + " is off");
                  }
              
                  void increaseHeatLevel() {
                      if (heatLevel == 0) {
                          on();
                      } else if (heatLevel < 3) {
                          heatLevel++;
                      } else {
                          off();
                      }
                  }
              }
              ~~~
              

            - `HeatedSeats` subsystem 在它 on 时会把 heat level 设为 1，在它 off 时设为 0。此外，我们提供 `increaseHeatLevel()` method，它实现以最大值为 3 来 increasing the heat level 的功能。

            - 
              ~~~
              public class StereoSystem {
                  private String description;
                  private String trackTitle;
                  private int volume;
              
                  StereoSystem() {
                      this.description = "Stereo system";
                      this.volume = 50;
                  }
              
                  void on() { System.out.println(description + " is turning on"); }
              
                  void off() { System.out.println(description + " is turning off"); }
              
                  void playTrack(String title) {
                      this.trackTitle = title;
                      System.out.println(title + " is playing");
                  }
              
                  public void pause() {
                      System.out.println("Track: \"" + trackTitle + "\" was paused");
                  }
              
                  public String getTrackTitle() {
                      return ("The current track is: \"" + trackTitle + "\"");
                  }
              
                  public void setVolume(int volume) {
                      if (volume > 100) {
                          this.volume = 100;
                      } else if (volume < 0) {
                          this.volume = 0;
                      } else {
                          this.volume = volume;
                      }
                  }
              
                  public int getVolume() {
                      return volume;
                  }
              }
              ~~~
              

            - `StereoSystem` 是我们要添加到 `CarFacade` 的最后一个 subsystem。它也可以被 turned on 和 turned off。`StereoSystem` 可以用 `playTrack()` method 播放你想要的 track，用 `pause()` method 暂停它，并设置 volume。

            - 现在让我们创建 `CarFacade`。 这个 Facade 应该包含上面提到的所有 subsystems 并 implement 所需的 algorithm。在我们的例子中，我们决定打开 `Engine`*、*`HeatedSeats` 和 然后 `StereoSystem` ，并使用一个默认 track。尝试这些 subsystems 的其他 features，让你的想象力成为唯一的限制。

            - 
              ~~~
              class CarFacade {
                  private Engine engine;
                  private HeatedSeats heatedSeats;
                  private StereoSystem stereoSystem;
              
                  CarFacade(Engine engine, HeatedSeats heatedSeats, StereoSystem stereoSystem) {
                      this.engine = engine;
                      this.heatedSeats = heatedSeats;
                      this.stereoSystem = stereoSystem;
                  }
              
                  public void turnOnCar() {
                      engine.on();
                      heatedSeats.on();
                      stereoSystem.on();
                      stereoSystem.playTrack("Queen – I'm in love with my car");
                  }
              
                  public void turnOffCar() {
                      engine.off();
                      heatedSeats.off();
                      stereoSystem.off();
                  }
              
                  public void increaseHeatedSeats() {
                      heatedSeats.increaseHeatLevel();
                  }
              
                  public void playTrack(String title) {
                      stereoSystem.playTrack(title);
                  }
              }
              ~~~
              

            - 如你所见，我们使用 composition 实现了一个带有三个 subsystems 的 Facade [design pattern](https://hyperskill.org/learn/step/5527)。Composition 与 inheritance 不同，可以使你的 system 的 architecture 更灵活。然而，这个说法值得单独一个 topic。

            - 最后，在组合 main system 和 subsystems 之后，我们可以进入 test drive！

            - 
              ~~~
              Engine engine = new Engine();
              StereoSystem stereoSystem = new StereoSystem();
              HeatedSeats heatedSeats = new HeatedSeats();
              
              CarFacade carFacade = new CarFacade(engine, heatedSeats, stereoSystem);
              
              carFacade.turnOnCar();
              System.out.println();
                 for (int i = 0; i < 5; i++) {
                    Thread.sleep(1500);
                    System.out.println("Driving to work... " + i + "km");
                    switch (i) {
                       case 1:
                          Thread.sleep(500);
                          carFacade.playTrack("Queen – Bohemian Rhapsody");
                          break;
                       case 2:
                          Thread.sleep(500);
                          carFacade.playTrack("Queen – I want to break free");
                          break;
                       case 3:
                          Thread.sleep(500);
                          carFacade.playTrack("Queen – Another one bites the dust");
                          break;
                       case 4:
                          Thread.sleep(500);
                          carFacade.playTrack("Queen – Scandal");
                          break;
                    }
                 }
              System.out.println("\nWe have arrived");
              Thread.sleep(1000);
              carFacade.turnOffCar();
              ~~~
              

            - 而最终输出看起来不错：

            - 
              ~~~
              Engine is on
              HeatedSeats System is on
              Stereo system is turning on
              Queen – I'm in love with my car is playing
              
              Driving to work... 0km
              Driving to work... 1km
              Queen – Bohemian Rhapsody is playing
              Driving to work... 2km
              Queen – I want to break free is playing
              Driving to work... 3km
              Queen – Who wants to live forever? is playing
              Driving to work... 4km
              Queen – Scandal is playing
              
              We have arrived
              Engine is off
              HeatedSeats System is off
              Stereo system is turning off
              ~~~
              

          - 结论

            - 1）当你想要为 complex system 提供 simple interface 时，使用 Facade。Facade 提供某种适合大多数 customers 的 default system。

            - 2）Facade 将允许把 subsystem 既与 customers 分离，也与其他 subsystems 分离，这反过来增加了 independence 和 portability。

            - 3）Facade 并不阻止 applications 在必要时直接访问 subsystem classes。

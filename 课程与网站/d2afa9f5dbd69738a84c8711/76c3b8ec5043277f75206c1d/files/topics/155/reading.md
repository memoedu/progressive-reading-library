# Covariant return types

## Computer science

### Programming languages

#### Java

##### Code organization

###### Object-oriented programming

###### Class hierarchies

###### Overriding methods

###### Covariant return types

            - 如你所知，**[method overriding](https://hyperskill.org/learn/step/3539)** 是一种在 subclass method 中为 superclass method 提供新行为的机制。

            - Method overriding 遵循一组特定规则。当你 override 一个 superclass method 时，subclass method 的 name 和 parameters 必须与 superclass method 的完全一致。然而，return type 的情况略有不同。subclass method 可以返回与 superclass method 相同的 type，或该 return type 的 subtype。这一特性被称为 **covariant return type**。

            - 它如何工作

              - Covariant return type 允许你 narrow（而不是 widen）overridden method 的 return type，也就是使它更 specific。

              - 下图展示了关于 type B 的 covariance。如果 superclass method 返回 B，那么 overriding subclass method 可以返回 B、D 或 E，但不能返回 A、C 或 F。

              - ![](../../media/0a3b4ef1884fdf32cd8602e67ba0953b873157565ff6b6bef69545178e802601.png)

              - **关于 type B 的 Covariance** 

              - 让我们考虑以下代码：

              - 
                ~~~
                class SuperType { }
                
                class SubType extends SuperType { }
                
                class A {
                    
                    public SuperType getType() {
                        return new SuperType();
                    }
                }
                
                class B extends A {
                    
                    @Override
                    public SubType getType() {
                        return new SubType();
                    }
                }
                ~~~
                

              - 在这个例子中，class `SubType` 继承自 `SuperType`。`A` 的 method `getType` 返回 `SuperType` 的一个 instance，但 class `B`（它 extends A）的 overridden method `getType` 返回 `SubType` 的一个 instance。没有 compile-time errors，这个 overriding 工作完美。

              - 然而，下一个例子无法 compile：

              - 
                ~~~
                class A {
                    
                    public SubType getType() {
                        return new SubType();
                    }
                }
                
                class B extends A {
                    
                    @Override
                    public SuperType getType() {
                        return new SuperType();
                    }
                }
                ~~~
                

              - 这里，class `A` 的 method `getType` 返回 `SubType` 的一个 instance，而 class `B` 的 overridden method `getType` 返回 `SuperType` 的一个 instance。它不是 covariant return type，所以这段代码无法 compile。

            - 总结

              - 记住，当 overriding 时，subclass method 的 return type 可以是 superclass method 的 return type 的相同 type 或 subclass。Covariance 总是沿着 hierarchy 向下变化。

              - It is also important to note that the covariant return types are possible only for non-primitive return types.

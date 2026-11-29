# Generics and Reflection

## Computer science

### Programming languages

#### Java

##### Code organization

###### Generic programming

###### Generics internals

###### Generics and Reflection

          - [Type erasure](https://hyperskill.org/learn/step/10088) 在 compile time 移除关于 [generic classes](https://hyperskill.org/learn/step/10088) 的 parameter types 的信息。如果在 runtime 给你一个 generic class 的 object，通常不可能检查实际使用的是哪个 parameter。然而，如果你能访问一个 object 的 reference，reflection 特性可能提供关于该 object 的 parameters 的信息。

          - Reflection 涉及一组描述一个 class 内部运作的 classes `Class`、`Method` 和 `Field`。给定一个 object 的 reference，你可以访问这些 classes 来检索关于 generic [type parameters](https://hyperskill.org/learn/step/10088) 的信息。 

          - 
            ~~~
            void testArgument(SomeClass object) throws Exception {
                Class clazz = object.getClass();
                Field field = clazz.getDeclaredField("fieldName");
                Method method = clazz.getDeclaredMethod("methodName");
            }
            ~~~
            

          - Print parameters

            - 获得关于 parameters 的完整信息的最简单方式是通过 `toGenericString` method，它常见于 `Field`、`Method` 和 `Class`。考虑以下 class：

            - 
              ~~~
              class SomeClass<T> {
                  public Map<String, Integer> map;
                  public List<? extends Number> getList(T obj){
                      return List.of();
                  }
              }
              ~~~
              

            - 以下 code snippet 展示了如何在 runtime 打印一个 class 的 details：

            - 
              ~~~
              System.out.println(SomeClass.class.toGenericString()); // class SomeClass<T>
              
              Field mapField = SomeClass.class.getDeclaredField("map");
              System.out.println(mapField.toGenericString()); // public java.util.Map<java.lang.String, java.lang.Integer> SomeClass.map
              
              Method method = SomeClass.class.getDeclaredMethod("getList", Object.class);
              System.out.println(method.toGenericString()); // public java.util.List<? extends java.lang.Number> SomeClass.getList(T)
              ~~~
              

          - Parameterized type

            - `toGenericString` method 相当有用，但有时你需要逐个获取 parameters，而不是得到一个 summary string。对于这种情况，reflection classes 有 `ParameterizedType` interface。它描述 [parameterized types](https://hyperskill.org/learn/step/10088)，并通过 method `getActualTypeArguments` 提供一个 parameter types 的 array。

            - 为了说明如何使用 `ParameterizedType` interface，让我们考虑以下 class：

            - 
              ~~~
              public class DataHolder {
                  public Map<String, Integer> data;
              
                  public void setData(Map<String, Integer> data) {
                      this.data = data;
                  }
              
                  public Map<String, Integer> getData() {
                      return data;
                  }
              }
              ~~~
              

            - 假设你想发现 data field 使用的是哪个 parameter。`Field` class 的 `getGenericType` method 产生一个包含此类信息的 `ParameterizedType` object。

            - 
              ~~~
              Field field = DataHolder.class.getDeclaredField("data");
              ParameterizedType parameterizedType = (ParameterizedType) field.getGenericType();
              
              Type rawType = parameterizedType.getRawType(); // interface java.util.Map
              Type[] argumentTypes = parameterizedType.getActualTypeArguments(); // class java.lang.String, class java.lang.Integer
              
              // or you can get type name as a String
              String arg1TypeName = argumentTypes[0].getTypeName(); // java.lang.String
              String arg2TypeName = argumentTypes[1].getTypeName(); // java.lang.Integer
              ~~~
              

            - 一个 method 可能有一个 parameterized argument 和 return type。对于这两种情况，`Method` class 也提供 `ParameterizedType`。例如，可以检查 `getData` method 的 return type

            - 
              ~~~
              Method method = DataHolder.class.getMethod("getData");
              ParameterizedType parameterizedType = (ParameterizedType) method.getGenericReturnType();
              ~~~
              

            - 或 `setData` method 的 arguments。

            - 
              ~~~
              Method method = DataHolder.class.getMethod("setData", Map.class);
              Type[] parameterTypes = method.getGenericParameterTypes();
              ParameterizedType parameterizedType = (ParameterizedType) parameterTypes[0]; // method has a single parameter
              ~~~
              

          - Wildcard type

            - `ParameterizedType` 允许我们提取像 `List<String>` 或 `Map<K, V>` 这样的 types 的 parameters，但它没有用于提取 wildcard parameters 的 bounds 的 methods。 

            - 以下是一个包含 [wildcard type](https://hyperskill.org/learn/step/10088) 的 field 的示例：`List<? extends Number> wildcardField`。使用 `ParameterizedType`，我们可以获得 `? extends Number` parameter，但无法获得它的 upper 或 lower bounds：

            - 
              ~~~
              Field field = ...
              ParameterizedType parameterizedType = (ParameterizedType) field.getGenericType();
              Type type = parameterizedType.getActualTypeArguments()[0]; // ? extends Number
              ~~~
              

            - 为了检查 wildcard types 的 bounds，reflection 提供 WildcardType interface：

            - 
              ~~~
              WildcardType wildcardType = (WildcardType) parameterizedType.getActualTypeArguments()[0]; // There is a single parameter
              System.out.println(wildcardType.getLowerBounds()); // empty
              System.out.println(wildcardType.getUpperBounds()); // Number
              ~~~
              

          - Type variable

            - 我们已经介绍了如何分析 parameterized class `DataHolder`。让我们看看它的 generic 版本：

            - 
              ~~~
              class GenericDataHolder<K extends String, V extends Number> {
                  public Map<K, V> data;
              
                  public void setData(Map<K, V> data) {
                      this.data = data;
                  }
              
                  public Map<K, V> getData() {
                      return data;
                  }
              }
              ~~~
              

            - 对于包含 [type variables](https://hyperskill.org/learn/step/10088)（例如 `<K extends String, V extends Number>`）的 classes，`TypeVariable` class 允许我们检索关于 types 的详细信息。与 `WildcardType` interface 类似，这个 class 提供一个用于检索 type bounds 信息的方法。我们可以通过从 `Class` 或 `Method` object 调用 `getTypeParameters` method 来初始化一个 `TypeVariable` objects 的 list。 

            - 
              ~~~
              TypeVariable<Class<GenericDataHolder>>[] typeVariables = GenericDataHolder.class.getTypeParameters();
              System.out.println("Type variables count " + typeVariables.length);
              
              System.out.println(typeVariables[0]); // K
              System.out.println("First type var upper bound " + typeVariables[0].getBounds()[0]); // java.lang.String
              
              System.out.println(typeVariables[1]); // V
              System.out.println("Second type var upper  bound " + typeVariables[1].getBounds()[0]); // java.lang.Number
              ~~~
              

          - Generic Array type

            - `GenericArrayType` interface 提供了一种分析 generic arrays 的方式。让我们应用它来检索一个 `T[] genericArrayField` field 的 type：

            - 
              ~~~
              Field field = DataHolder.class.getDeclaredField("genericArrayField");
              GenericArrayType arrayType = (GenericArrayType) field.getGenericType();
              System.out.println(arrayType); // T[]
              System.out.println(arrayType.getGenericComponentType()); // T
              ~~~
              

          - Generic ancestor 和 interfaces

            - Reflection 也允许我们 obtain generic interfaces 的 types。让我们考虑这个 example：

            - 
              ~~~
              // Generic interface
              interface GenericInterface<T> {}
              
              // Class that implements generic interface with some type argument
              class SomeClass implements GenericInterface<Boolean> {}
              
              SomeClass.class.getGenericInterfaces(); // GenericInterface<java.lang.Boolean>
              ~~~
              

            - 同样的 approach 适用于 fetching 一个 parent generic class 的 parameters。唯一的区别是我们会使用 `getGenericSuperclass` method，而不是 `getGenericInterfaces()` method。

          - Bridge method

            - 让我们回顾这个 generic class：

            - 
              ~~~
              class Data<T> {
                  private T data;
              
                  public T get() {
                      return data;
                  }
              
                  public void set(T data) {
                      this.data = data;
                  }
              }
              ~~~
              

            - 以及它的 successor：

            - 
              ~~~
              public class NumberData extends Data<Number> {
                  public void set(Number number) {
                      System.out.println("NumberData set");
                      super.set(number);
                  }
              }
              ~~~
              

            - 正如在 [Type Erasure](https://hyperskill.org/learn/step/10086) 中所解释的，compiler 为 `get` 和 `set` generates [bridge methods](https://hyperskill.org/learn/step/10088) 以 preserve type safety。我们可以通过 `Method` class 中的 `isBridge` method 检查一个 runtime method 是否为 bridge method：

            - 
              ~~~
              for (Method method : NumberData.class.getMethods()) {
                  if (method.isBridge()) {
                      System.out.println(method.getName());
                  }
              }
              ~~~
              

            - 这个 code snippet 只 prints bridge methods 的 names。

          - Conclusion

            - 在 compilation 期间，type erasure removes 关于 parameters 的 information。一个 generic object 不包含关于它使用哪些 parameters 的 information。然而，对这样一个 object 的 reference 仍将持有这个 information。我们可以通过一个称为 reflection 的 feature retrieve type information。Reflection 由一组 classes 和 interfaces 组成，它们提供关于 parameters 的 details。Reflection 还可以 reveal compiler generated 的 methods，例如 bridge methods。

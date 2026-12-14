# 1.成员变量的方法注解
类似于java中setName和getName方法。python中提供了`@property`和`@属性名.setter`装饰器实现相同的效果。
使用方法：
```python
dog = Dog('柯基')
# 自动调用setter
dog.breed = '柯基'
# 自动调用getter
print(dog.breed)
```
注意事项：<br/>
- setter/deleter必须与property方法同名‌
- property必须在setter前
## 1.1.property属性
作用：将方法变为属性，简化调用（直接表现就是可以省略括号）。类似于java中的getName<br/>
property的两种使用方式：
- 装饰器 即：在方法上应用装饰器
- 类属性 即：在类中定义值为property对象的类属性

### 1.1.1.property作为装饰器
有三种装饰器：
- getter：`@property`修饰方法，将该方法转换为属性（属性可以作为另外两种装饰器的衍生使用），假设修饰的方法为price。获取值`ret = price`
- setter：用于设置值。`@price.setter`，方法定义为`price(self, value)`, 赋值使用方式`price = 3`
- deleter：删除值使用。`@price.deleter`, 方法定义为`price(self)`
```python
class A:
    def __init__(self):
        self.original_price = 10
        
    @property
    def price(self):
        return 100
    
    @price.setter
    def price(self, value):
        self.original_price = value
    
    @price.deleter
    def price(self):
        del self.original_price
        
a = A()
ret = a.price # 调用属性。获取商品价格
a.price = 20  # 赋值。修改商品原价
del a.price   # 删除商品原价
```

**property属性的定义和调用要注意一下几点：**
- 1.定义时，在实例方法的基础上添加 `@property` 装饰器；并且仅有一个self参数
- 2.调用时，无需括号
### 1.1.2.类属性方式
创建值为property对象的类属性。
property方法中有个四个参数:
- 第一个参数是方法名，调用 对象.属性 时自动触发执行方法
- 第二个参数是方法名，调用 对象.属性 ＝ XXX 时自动触发执行方法
- 第三个参数是方法名，调用 del 对象.属性 时自动触发执行方法
- 第四个参数是字符串，调用 对象.属性.__doc__ ，此参数是该属性的描述信息

```python
class Foo:
    def get_bar(self):
        return 'laowang'

    BAR = property(get_bar)

obj = Foo()
reuslt = obj.BAR  # 自动调用get_bar方法，并获取方法的返回值
print(reuslt)
```

完整的使用代码示例：
```python
class Goods(object):

    def __init__(self):
        # 原价
        self.original_price = 100
        # 折扣
        self.discount = 0.8

    def get_price(self):
        # 实际价格 = 原价 * 折扣
        new_price = self.original_price * self.discount
        return new_price

    def set_price(self, value):
        self.original_price = value

    def del_price(self):
        del self.original_price

    PRICE = property(get_price, set_price, del_price, '价格属性描述...')

obj = Goods()
obj.PRICE         # 获取商品价格
obj.PRICE = 200   # 修改商品原价
del obj.PRICE     # 删除商品原价
```
# 2.classmethod和staticmethod注解
方法注解。两者的调用上相似，但实际代表的含义不同。如下：
- classmethod：表示方法属于类对象。常用于：替代构造方法、类状态修改（即成员变量）
- staticmethod： 表示方法为静态方法。
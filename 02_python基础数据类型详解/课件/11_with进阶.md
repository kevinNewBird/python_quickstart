# 1.with的功能
系统资源如文件、数据库连接、socket 而言，应用程序打开这些资源并执行完业务逻辑之后，必须做的一件事就是要关闭（断开）该资源。<br/>
- 普通版 (潜在隐患：异常将导致文件资源无法归还)：
```python
def m1():
    f = open("output.txt", "w")
    f.write("python之禅")
    f.close()
```

- 进阶版（try...finally...）：
```python
def m2():
    f = open("output.txt", "w")
    try:
        f.write("python之禅")
    except IOError:
        print("oops error")
    finally:
        f.close()
```

- 高级版（with）:
```python
def m3():
    with open("output.txt", "r") as f:
        f.write("Python之禅")
```

open 方法的返回值赋值给变量 f，当离开 with 代码块的时候，系统会自动调用 f.close() 方法， with 的作用和使用 try/finally 语句是一样的。那么它的实现原理是什么？在讲 with 的原理前要涉及到另外一个概念，就是上下文管理器（Context Manager）。
# 2.上下文context
## 2.1.上下文管理器的实现方式
### 2.1.1.类方法实现
任何实现了 __enter__() 和 __exit__() 方法的对象都可称之为上下文管理器，上下文管理器对象可以使用 with 关键字。显然，文件（file）对象也实现了上下文管理器。<br/>

那么文件对象是如何实现这两个方法的呢？我们可以模拟实现一个自己的文件类，让该类实现 __enter__() 和 __exit__() 方法:
- `_enter__()` 方法返回资源对象，这里就是你将要打开的那个文件对象，
- `__exit__()` 方法处理一些清除工作
```python
class File():

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        print("entering")
        self.f = open(self.filename, self.mode)
        return self.f

    def __exit__(self, *args):
        print("will exit")
        self.f.close()
```
回到File的with使用代码, 分析如下：
- 1.`with File('out.txt', 'w')`的返回值是方法`__enter__`返回的资源对象
- 2.如果发生异常或者执行结束，那么就会自动调用File类中的`__exit__`方法完成清除工作
```python
with File('out.txt', 'w') as f:
    print("writing")
    f.write('hello, python')
```

### 2.1.2.使用contextmanager修饰器
Python 还提供了一个 contextmanager 的装饰器，更进一步简化了上下文管理器的实现方式。通过 yield 将函数分割成两部分，yield 之前的语句在 `__enter__` 方法中执行，yield 之后的语句在 `__exit__`方法中执行。紧跟在 yield 后面的值是函数的返回值。<br/>

```python
from contextlib import contextmanager

@contextmanager
def my_open(path, mode):
    f = open(path, mode)
    yield f
    f.close()

# 调用 
with my_open('out.txt', 'w') as f:
    f.write("hello , the simplest context manager")
```

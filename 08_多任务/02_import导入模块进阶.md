# 1.导入方式
|    导入方式    |            语法示例             |              适用场景              |
| :------------: | :-----------------------------: | :--------------------------------: |
|  **完整导入**  |           `import os`           | 需要使用模块多个功能，避免命名冲突 |
| **选择性导入** | `from datetime import datetime` |    仅需要特定函数/类，简化代码     |
|  **别名导入**  |      `import pandas as pd`      |        模块名过长，高频调用        |
|  **相对导入**  |   `from .utils import helper`   |          包内模块相互调用          |
|  **动态导入**  | `importlib.import_module("os")` |     运行时根据条件动态加载模块     |


下面介绍一些不常用的导入方式，以及对上述部分导入做补充说明。<br/>
<font color="red">**注意：import是一次导入，不会重复导入。**</font>
## 1.1.通配符导入（不推荐）
使用 from 模块名 import *，会将模块中所有不以单下划线 _ 开头的公开内容导入到当前命名空间。<br/>
警告：这种方式极易引发命名冲突（覆盖已有变量），严重违反 PEP 8 编码规范，仅建议在交互式环境（如 Jupyter Notebook）中临时使用。

## 1.2.相对导入
在大型项目中，使用 . 表示当前目录，.. 表示上级目录。这种方式基于当前模块的包结构来解析路径。<br/>

<font color="red">**注意：仅限包内使用**（即文件夹中含有`__init__.py`）</font>

```python
# 导入同级模块
from . import sibling_module
# 导入上级包中的模块
from ..parent_package import module
```

## 1.3.选择性导入
使用 `from 模块名 import 函数/类/变量`，导入后可以直接使用，无需加模块名前缀。
```python
from math import sqrt
print(sqrt(16))  # 输出: 4.0
```

## 1.4.动态导入（运行时导入）
使用标准库 importlib 可以**在程序运行时根据字符串动态导入模块**，常用于插件系统或延迟加载。<br/>
注意：
- 模块是尚未导入的（而不是已经成功导入的）
- 使用场景：插件系统、按需加载、配置驱动导入
- import_module 只能帮你把模块导入进来

```python
import importlib
# 1.导入简单的模块
math_module = importlib.import_module("math")
print(math_module.pi)

# 2.导入深层次的模块
# 假设当前文件在 a.b 中，想动态导入 a 包下的同级模块 c
# 等价于 from .. import c (如果是在更深的子包中) 或 from a import c
c_module = importlib.import_module(".c", package="a")

# 3.进一步实现类似 from a.b import my_func 的效果，需要结合 Python 的内置函数 getattr() 来提取模块中的具体对象
# 3.1. 先导入模块
b_module = importlib.import_module("a.b")
# 3.2. 再获取模块中的具体函数或类
my_func = getattr(b_module, "my_func")
```
# 2.import搜索路径
## 2.1.查看程序的导入模块路径
关于路径的解释说明：
- 1.'' 表示当前路径
- 2.列表中的路径的先后顺序代表了python解释器在搜索模块时的先后顺序
```python
import sys

print(sys.path)
```
## 2.2.程序执行时添加新的模块路径
```python
# 1.方式1： 使用append。插入列表尾部
sys.path.append('/home/itcast/xxx')
# 2.方式2:  使用insert。插入列表首位，可以确保优先搜索这个路径
sys.path.insert(0, '/home/itcast/xxx')
```
## 2.3.模块重新导入
区分情况：
- 1.首次导入，可以通过import_module；
- 2.已经导入过的模块，使用reload（reload只能接受模块）。

reload的使用：
```python

# 1.简单的重新导入
import my_module
from importlib import reload

# 1.1.修改 my_module.py 后
reload(my_module)

# 2.多层次导入模块（如果b是a包里的函数或类，不能reload）
import a.b  # （推荐） importlib.reload(b)
from a import b
# 此时 a.b 和 b 指向同一个模块对象，reload 后会更新这个模块对象。
importlib.reload(b)
```
两者组合使用：
```python
import importlib

module = importlib.import_module("my_module")

# 修改 my_module.py 后
module = importlib.reload(module)
```
# 3.多个模块导入问题
对于不可变数据要尤其注意。可变数据要注意不要改变指向的地址，即不要新建对象改变指向。
## 3.1.定义通用类common.py
```python
# 对于不可变数据类型
HANDLE_FLAG = False
```
## 3.2.不同模块导入
- 1.使用`import common`方式
- 2.使用`from common import HANDLE_FLAG`方式

两者的含义不同：
- 1.`import common`方式在使用时，common**指向**的是`common.py`模块，实际还是使用的`common.py`的**变量名**，所以修改会同步
- 2.而`import common import HANDLE_FLAG`，HANDLE_FLAG指向了common.py模块里的变量的值，所以相当于在当前模块里新建变量HANDLE_FLAG, 将其**指向**`common.HANDLE_FLAG`的**值**,所以要想保证修改同步，需要使用`global`关键字

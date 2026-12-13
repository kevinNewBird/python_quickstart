from typing import Iterable


class MyList(object):

    def __init__(self):
        self.items = []
        self.current = 0

    # 1.实现__iter__方法，比较对象为可迭代对象
    def __iter__(self):
        return self

    # 2.实现__next__方法，数据迭代取值
    def __next__(self):
        if self.current < len(self.items):
            item = self.items[self.current]
            self.current += 1
            return item
        else:
            # 数据末尾抛出异常
            raise StopIteration

    # 3.实现添加数据方法
    def add(self, item):
        self.items.append(item)


# 1.实例化并添加数据
l = MyList()
l.add(1)
l.add(2)
l.add(3)
print("是否为可迭代对象：", isinstance(l, Iterable))

# 2.遍历列表
for item in l:
    print(item)

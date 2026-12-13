from greenlet import greenlet
import time

def test1():
    while True:
        print("---A--")
        # 执行改代码，暂停并将会切换到test2
        gr2.switch()
        print("---A done---")
        time.sleep(0.5)

def test2():
    while True:
        print("---B--")
        # 执行改代码，暂停并将会切换到test1
        gr1.switch()
        print("---B done---")
        time.sleep(0.5)

gr1 = greenlet(test1)
gr2 = greenlet(test2)

#1.入口：暂停并切换到gr1中运行
gr1.switch() # 进入test1函数

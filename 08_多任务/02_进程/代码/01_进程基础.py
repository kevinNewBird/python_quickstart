import time
from multiprocessing import Process

def task1():
    while True:
        print("task1", "-"*20)
        time.sleep(1)

def task2():
    while True:
        print("task2", "-"*20)
        time.sleep(1)


if __name__ == '__main__':
    # 1.创建进程对象
    p1 = Process(target=task1)
    p2 = Process(target=task2)

    # 2.启动进程
    p1.start()
    p2.start()

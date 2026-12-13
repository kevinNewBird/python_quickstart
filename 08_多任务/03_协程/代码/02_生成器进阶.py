import time


def task1():
    while True:
        print("---1---")
        time.sleep(0.1)
        yield

def task2():
    while True:
        print("---2---")
        time.sleep(0.1)
        yield

def main():
    # 1.实例生成器对象
    t1 = task1()
    t2 = task2()
    while True:
        next(t1) # 执行到task1的yield会暂停task1，回到main函数的while循环中，继续执行本循环代码
        next(t2) # 执行到task2的yield...同上

if __name__ == "__main__":
    main()
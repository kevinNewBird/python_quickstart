import threading
import time

# 定义全局变量
g_num = 0
# 创建锁
mutex = threading.Lock()


def task1(total):
    global g_num
    # 上锁
    mutex.acquire()
    for i in range(total):
        g_num += 1

    # 释放锁
    mutex.release()
    print("-" * 10, "in task1 g_num=%d" % g_num, "-" * 10)


def task2(total):
    global g_num
    # 上锁
    mutex.acquire()
    for i in range(total):
        g_num += 1
    # 释放锁
    mutex.release()
    print("-" * 10, "in task2 g_num=%d" % g_num, "-" * 10)


if __name__ == '__main__':
    # 1.创建线程对象
    t1 = threading.Thread(target=task1, args=(10000,))
    t2 = threading.Thread(target=task2, args=(10000,))
    # 2.启动线程
    t1.start()
    t2.start()

    time.sleep(3)
    print("-" * 10, "in main g_num=%d" % g_num, "-" * 10)
    print("=============main finish=============")

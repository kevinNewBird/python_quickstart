import threading
import time


def dance():
    print("sing start....\n")
    time.sleep(5)
    print("sing finish....\n")


if __name__ == '__main__':
    # 1.创建线程对象
    dispatcher = threading.Thread(target=dance)
    # 2.启动线程
    dispatcher.start()
    # 注意：多线程程序的执行顺序是不确定的
    count = 0
    while count < 5:
        # 打印所有线程信息，使用enumerate
        print(threading.enumerate())
        time.sleep(1)
        count += 1
    print("=============main finish=============\n")
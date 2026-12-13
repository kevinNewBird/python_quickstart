import gevent
from gevent import monkey

# （***）打补丁：monkey
monkey.patch_all()


def f(n):
    for i in range(n):
        print(gevent.getcurrent(), i)
        # 实现协程任务切换的关键操作：延时
        gevent.sleep(0.5)


# spawn方法：创建一个对象，第一个参数指定协程将来去哪个函数执行，第二个参数为任务函数的参数
g1 = gevent.spawn(f, *(5,))  # 没有耗时操作
g2 = gevent.spawn(f, 5)
g3 = gevent.spawn(f, 5)

# 1.join是一个阻塞，所以此时gevent自动切换
# 1.1.阻塞操作，满足gevent的延时切换条件，此时切换到g1指定的任务函数中执行（函数内部还有延时操作，那么gevent将会再次自动切换）
# g1.join()
# g2.join()
# g3.join()
gevent.joinall([
    g1, g2, g3
])

# 主线程一结束，协程也终止

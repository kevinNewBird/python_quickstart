import multiprocessing as mp


def download_resource(q: mp.Queue):
    """下载数据"""
    # 1.模拟从网上下载数据
    web_data = [11, 22, 33]
    # 2.向队列中写入数据
    for item in web_data:
        q.put(item)

    print("---下载器已经下载完了数据并且存入到队列中---")


def analysis_data(q: mp.Queue):
    """数据处理"""
    waitting_analysis_data = list()
    while True:
        data = q.get()
        waitting_analysis_data.append(data)

        if q.empty():
            break
    # 模拟数据处理
    print(":::>>>已处理数据%s" % str(waitting_analysis_data))

if __name__ == '__main__':
    # 1.创建一个队列
    q = mp.Queue()
    # 2.创建进程对象
    p1 = mp.Process(target=download_resource, args=(q,))
    p2 = mp.Process(target=analysis_data, args=(q,))

    # 3.启动子进程
    p1.start()
    # 需要开启join，否则抛出异常： FileNotFoundError: [Errno 2] No such file or directory
    p1.join()  # 等待资源下载完成

    p2.start()
    p2.join()  # 等待数据处理结束

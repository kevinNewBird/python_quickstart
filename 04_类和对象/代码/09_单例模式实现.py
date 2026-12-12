from mimetypes import init


class MusicPlayer(object):
    instance = None  # 类属性，记录实例引用地址
    initial = False  # 类属性，记录是否初始化

    def __new__(cls, *args, **kwargs):
        # 1.分配内存空间
        if cls.instance is None:
            print(":::>>> 为MusicPlayer分配内存空间")
            cls.instance = super().__new__(cls)
        # 2.返回引用地址
        return cls.instance

    def __init__(self):
        if MusicPlayer.initial:
            return

        print(":::>>> MusicPlayer执行初始化")
        MusicPlayer.initial = True


# 创建多个对象
player1 = MusicPlayer()
print(player1)

print("=" * 50)
player2 = MusicPlayer()
print(player2)

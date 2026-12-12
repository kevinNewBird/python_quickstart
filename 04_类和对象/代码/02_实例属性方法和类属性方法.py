class Student:
    count: int = 0  # 定义类属性，被所有对象共有，类似java中的静态变量

    def __init__(self, name=None, age=None):  # 实例方法，第一个参数必须是self
        self.name = name  # 定义实例属性
        self.__age = age  # 定义实例属性，赋值调用：self.实例属性名

        # 创建次数统计。类属性的调用：类名.类属性名
        Student.count += 1

    def __str__(self):
        print(f"Student:[name={self.name}, age={self.__age}]")

    # 定义类方法
    @classmethod
    def statistic(cls):
        print("创建的对象数量：%d\n" % (cls.count,))


stu: Student = Student()
stu.__str__()  # Student:[name=None, age=None]

stu2: Student = Student("tommy", 17)
print(stu2.name)  # 打印公有成员变量
stu2.__str__()  # Student:[name=tommy, age=17]

# 调用类方法
Student.statistic()

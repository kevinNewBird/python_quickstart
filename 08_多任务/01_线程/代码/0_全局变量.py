# 1.不可变数据类型--整型
num = 1

# 2.可变数据类型--列表
nums1 = ["a", "b", "c"]
nums2 = ["a", "b", "c"]


def modify():
    # 1.1.不可变数据类型必须使用global修饰
    global num
    num += 1

    # 2.1.可变数据类型，修改数据：无需global修饰
    nums1.append("d")

    # 2.2.可变数据类型，改变了内存地址：须使用global修饰
    global nums2
    nums2 = nums2 + ["e"]


print("=" * 20, "修改前", "=" * 20)
print("%d\n" % num)   # 1
print("%s\n" % nums1) # ['a', 'b', 'c']
print("%s\n" % nums2) # ['a', 'b', 'c']

modify()

print("=" * 20, "修改后", "=" * 20)
print("%d\n" % num)    # 2
print("%s\n" % nums1)  # ['a', 'b', 'c', 'd']
print("%s\n" % nums2)  # ['a', 'b', 'c', 'e']

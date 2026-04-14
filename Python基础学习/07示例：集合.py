#  set集合，特点：无序，不可重复（自动去重）
# s = {}
# print(type(s))
# #如果集合中无内容，你将集合类型打印出来会发现不是set而是dict
#
# s1={123,'abc','王者荣耀'}
# print(s1)
# print(type(s1))

# s2 = {123,'王者',[]}
# print(s2)    # 打印出来会报错，提示 不能将“list”作为集合元素使用（不可哈希类型：“list”）
'''
# 不可哈希：python中的set集合进行数据存储的时候。需要对数据进行哈希计
算，根据计算出来的哈希值进行存储数据.
# set集合要求存储的数据必须是可以进行哈希计算的.
# 可哈希：不可变的数据类型，如：int，str，tuple元组，boll。
# 不可哈希：可变的数据类型，list列表，dict字典，set集合
'''

# s = set()   #创建空集合
# t = tuple()   #创建空元组
# l = list()    #创建空列表
# s = str()   #创建空字符串

# s = set()
# s.add('罪恶王冠')
# s.add('火影忍者')
# s.add('一人之下')
# print(s)
# s.pop()   #因为集合是无序的，所以用pop索引删除是，不能写索引位置数字，执行pop时是随机删除一个
# print(s)
# s.remove('一人之下')
# print(s)

# # 如果想要修改，必须先删除后增加
# s.remove('一人之下')
# s.add('你的名字')
# print(s)

# #集合的查询
# s = {'罪恶王冠','火影忍者','你的名字'}
# for item in s:
#     print(item)
# print(item)
#

#  交集 并集 差集
# s1 = {'罪恶王冠','火影忍者','你的名字'}
# s2 = {'一人之下','楚汉传奇','罪恶王冠'}
# print(s1 & s2)    #表示交集
# print(s1.intersection(s2))    #也表示交集
# print(s1 | s2)   #表示并集
# print(s1.union(s2))   #也表示并集
# print(s1 - s2)   #表示差集
# print(s1.difference(s2))    #也表示差集
# print(s1 ^ s2)   #对称差集
# print(s1.symmetric_difference(s2))    #也是对称差集


#   重要作用：可以去重
# s = {'张三','王二','吴迪'}
# print(s)
# s.add('张三')   #不会重复添加
# print(s)

s = ['张三','王二','吴迪','张三','王二','吴迪','张三','王二','吴迪']
print(s)
print(set(s))    #将列表变成集合就自动去重了
print(list(set(s)))   #将去重后的集合又变成列表，从而达到列表去重








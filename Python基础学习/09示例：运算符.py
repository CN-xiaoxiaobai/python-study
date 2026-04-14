#   1.算数运算（+, -, *, /, %, //，其中%表示余数,//表示商）
# print(10 % 3)    # 打印出来就是1
#
# #  作用：用户输一个数，判断是否为7的倍数
# n = int(input('输入数字：'))
# if n % 7 == 0:
#     print('是7的倍数')
# else:
#     print('不是7的倍数')
from operator import truediv

#   2.比较运算
#   >, <, >=,>= ,== ,!=
#   ==:判断两端是否相等，做条件判断
#   !=:判断两端是否不相等，做条件判断

#   3.赋值运算（=, +=, -=, *=,....）
# a = 30
# b = 40
# # 将a、b值互换
# beifen = a  #将a值备份
# a = b
# b = beifen
# print(a)
# print(b)
# 在python中 还有一种方法互换ab值 仅用于python
# a = 10
# b = 20
# a, b =b, a
# print(a)
# print(b)

#   a += b  就相当于是 a = a + b  ,简便写法，其他同理

#    4.逻辑运算
#  1.and：并且，左右两端同时成立结果才成立
#  2.or：或者，左右两端有一个成立结果就成立
#  3.not：非，非真既假，非假即真

# print(True and False and True)
# print(True or False or True)
# print(not False)
#
# # 模拟用户登录
# username = input('账号名称：')
# password = input('密码：')
# if username == 'qq123456' and password == '123456':
#     print('登录成功')
# else:
#     print('登录失败')

#  当and和or以及not同时出现的时候，最好加上括号，不会产生歧义或者不易理解的问题
#  如果没有括号怎么办？
#  记住运算顺序：先算括号 > 算not > 算and > 最后算or
# print(True and False or True and False or not True and True)
# print(False or False or False)

#    5.成员运算
# in：判断xx是否在xxx中出现了
# not in：判断xx是否不在xxx中出现
lst = [12,36,45,65,74]
print(36 in lst)
print(7 not in lst)
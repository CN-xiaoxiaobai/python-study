# # 1.字符串的格式化问题
# # 我叫xxx，今年xx岁，来自xxx爱好是xxx
# name = input('姓名：')
# age = int(input('年龄：'))
# address = input('来自：')
# hobby = input('爱好：')
# x = '我叫%s，今年%d岁，来自%s，爱好是%s' % (name,age,address,hobby)
# x1 = '我叫{}，今年{}岁，来自{}，爱好是{}'.format (name,age,address,hobby)
# x2 = f'我叫{name},今年{age},来自{address},爱好是{hobby},我的名字是{name}，年龄{age
# }'  #这种方式最常用
# print(x2)
from os import name
from shlex import join

# 2.索引和切片
# 索引：按照位置提取元素
# x = '阿玛特拉斯'
# print(x[3])   #提取x中第三个字，但需要注意的是在程序中数数是从0开始，所以这个字不是“特”而是“拉”
# print(x[-1])

# 切片：从一个字符串中提取一部分内容
# x = '我看的第一部动漫叫做罪恶王冠'   #比如我要切 罪恶王冠
# print(x[10:14])   #取不到14，实际是13，但是要写14
# print(x[:9])  # 如果从开头开始提取，0可省略
# print(x[10:]) # 如果切到结尾，结尾可省略，ps：如果开头结尾都省略，那就相当于整个没有切
# print(x[-4:-2]) # 只能从左往右切
# print(x[-2:-4])  #没结果，没内容！

# x = '我爱你'  # 可以给切片添加步长来控制方向
# print(x[::-1])  # -标识从右往左，你爱我

# 语法：x[start:end:step] 从start切到end，每step个元素出一个元素
# x = 'abcdefghigklmnopqrst'
# # print(x[2:11:3])   #结果就是cfi
# # print(x[-1:-6:-2])   #结果就是trp

# 3.字符串常规操作
# 字符串的操作一般不会对原字符串产生影响，一般是返回一个新的字符串
# 3.1字符串大小写转换
# s = 'python'
# s1 = s.capitalize()   #将字符串的首字母变成大写
# print(s)   #原字符串并不生效
# print(s1)

# s = 'i have a dream'
# s1 = s.title()   #单次的首字母变成大写
# print(s1)

# s = 'I HAVE A DREAM'
# s1 = s.lower()   #将所有字母变成小写
# print(s1)

# s = 'i have a dream'
# s1 = s.upper()   # 把所有字母变成大写
# print(s1)

# ※如何忽略大小写来进行判断 比如验证码
# verify_code = 'xDsZ'
# user_input = input(f'请输入验证码({verify_code}):')
# if verify_code.upper() == user_input.upper():
#     print('验证码正确')
# else:
#     print('验证码错误')

# verify_code = 'xDsZ'
# while True:
#     user_input = input(f'请输入验证码({verify_code}):')
#     if verify_code.upper() == user_input.upper():
#         print('验证码正确')
#         break
#     else:
#         print('验证码错误！')


#  3.2  替换和切割
# strip()  去掉字符串左右两端的空白符（包含空格，\t,\n,换行符）
# s = '    你好，  我叫  赛利亚！    '
# s1 = s.strip()     #去掉左右两端的空格
# print(s1)

# 案例
# username = input('请输入账号名称：').strip()   #将用户输入的空格去掉
# password = input('请输入账号密码：').strip()   #将用户输入的空格去掉
# if username == 'qq123456' and password == '123456':
#     print('登陆成功')
# else:
#     print('登录失败')

# replace(old,new) 字符串的替换
# s = '你好呀，我叫赛利亚'
# s1 = s.replace('赛利亚','小岛游六花')
# print(s1)

# s = 'my name is lisa'
# s1 = s.replace(' ','')
# print(s1)

# split(用什么去切割)   字符串切割,用什么切就会损失掉谁
# a = 'python_adon_23#_asd_cat'
# # lst = a.split('_')  # 切割之后的结果会放在列表中
# # print(lst)
# lst = a.split('_23#_')
# print(lst)

# 3.4 查找和替换
# s = '你好呀，我叫赛利亚'
# s1 =s.find('赛利亚')
# print(s1)   # 结果显示的是-1证明不存在
#
# s1 = s.index('赛利亚')
# print(s1)   #如果没有就是报错

# print('赛利亚' in s) #in可以做条件上的判断
# print('赛利亚' not in s) # not in 判断是否不存在

#判断
# name = input('请输入姓名：')
# if name.startswith('张'):     #判断字符串是以什么开头，endswith()判断字符串是以什么结尾
#     print('你姓张')
# else:
#     print('你不姓张')

# money = input('请输入金额：')
# if money.isdigit():      #判断字符串是否由整数组成
#     money = int(money)
#     if money > 100:
#         print('你有实力')
#     else:
#         print('实力不够')
# else:
#     print('输入有误，请检查')


# 3.5  补充和总结
# len（）
# s = 'hallo'
# print(len(s)) #  len代表length，长度，几个字符

# join（）
# s = 'av_dsad_123_sda_42142_ww'  # 切割 ，那将切割后反过来操作呢
# s1 = s.split('_')
# print(s1)
#
# # 反过来
# s = ['我','喜欢','看','动漫','你呢？']
# s1 =' '.join(s)
# print(s1)




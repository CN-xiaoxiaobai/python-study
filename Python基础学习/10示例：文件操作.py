#   10.1 找到这个文件，双击打开它
#  open（文件路径，mode=''，encoding=''）
#   文件路径：绝对路径，相对路径
#  1.绝对路径：
#      d:/文件名/xxx.txt
#  2.相对路径：
#      相对于当前你的程序所在的文件夹
import os
import time

# open('文件操作之测试一.txt')
# # open('../文件名')    #../表示当前程序所在文件夹的上一级文件夹
# open('../测试专用/测试专用一.txt')

#  mode（模式）：
#    mode='r'    #reed,读取
# f = open('文件操作之测试一.txt',mode='r',encoding='utf-8')

# f1 = f.read()   #全部读取
# print(f1)

# f2 = f.readline()  # 读取一行
# print(f2)
# f2 = f.readline().strip()     #读取的时候会带上这一行默认的换行符.strip（）是去掉这个换行符
# print(f2)

# f3 = f.readlines()   # 读取多行放在列表中
# print(f3)

# # ※最重要的一种文本读取方式
# f = open('文件操作之测试一.txt',mode='r',encoding='utf-8')
# for line in f.readlines():
#     print(line.strip())

#  mode（模式）：
#    mode='w'    #write,写
# 注：w模式下，如果文件不存在，会自动新建一个文件
# 注：w模式下，每一次open都会清空文件中的内容
# f = open('文件测试二',mode = 'w',encoding = 'utf-8')
# f.write('胡辣汤真好喝')
# f.close() # ※每次操作之后记得关闭链接

# #  练习：准备一个列表，要求把列表中每一项内容，写到文件当中
# lst = ['穿越火线','摩尔庄园','英雄联盟','绝地求生','三角洲行动']
# f = open('游戏.txt',mode = 'w',encoding = 'utf-8')   # 大多数情况下把open写在循环外面
# for i in lst:
#     f.write(i)
#     f.write('\n')
# f.close()

 # mode（模式）：
 #   mode='a'    #append,追加写入
# f = open('文件测试二',mode = 'a',encoding = 'utf-8')
# f.write('烩面真好吃')

# with： 上下文，不用手动去关闭一个文件。相当于省略.close（）
#   mode='a'    #append,追加写入
# with open('文件测试二',mode = 'r',e) as f:   #f = open()
#     f.read()

#   读取图片
# mode（模式）：
#   mode='rb'    #读取的是非文本文件，比如字节
# with open('纯钛锅.jpg', 'rb') as y:
#     for y1 in y:
#         print(y1)

#   文件的复制：
#   从源文件中读取内容，写入到新路径去
# with open('纯钛锅.jpg', 'rb') as f,\         #python是一行一行执行代码，“\”作用是将68、69行拦截成一行
#     open('../测试专用/纯钛锅2.jpg', 'wb') as g:
#     for a in f:
#         g.write(a)

#    文件修改
#   将文件中姓陈的改成姓张的、
#   补充：import os # 和操作系统相关的模块引入
#        import time # 和时间相关的模块
with open('人名单.txt','r',encoding='utf-8') as f,\
    open('人名单_副本.txt','w',encoding='utf-8') as g:
    for line in f:
        line = line.strip()
        if line.startswith('陈'):
            line = line.replace('陈','张')
        g.write(line)
        g.write('\n')
time.sleep(3)   #让系程序休息3秒钟
# 删除源文件
os.remove('人名单.txt')
time.sleep(3)   #让系程序休息3秒钟
# 把副本文件重命名
os.rename('人名单_副本.txt','人名单.txt')
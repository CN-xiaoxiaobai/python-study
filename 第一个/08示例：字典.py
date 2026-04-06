#  首先，字典是以键值对的形式进行存储数据的
#  字典的表示方式：{key:value,key2:value,,key3:value}
#
# dic = {'鸣人':'火影忍者','樱满集':'罪恶王冠','游六花':'中二病'}
# val = dic['樱满集']  #用起来就是直接把索引换成了key
# print(val)

#  字典的key必须是可哈希的数据类型，value可以是任何数据类型
# dic = {[]:'123'}
# print(dic)          #会报错，因为列表属于不可哈希的类型
#
# dic = {'罪恶王冠':['樱满集','蝶祈']}
# print(dic)    #正常运行


#  ※ 4.2字典的增删改查
#  4.21 字典的增加
# dic = dict()
# dic['罪恶王冠'] = '樱满集'    #在字典中这样可以直接增加，同样操作在列表中是修改
# dic['数字'] = 123
# print(dic)
# dic['数字'] = 456   #注意，当增添相同key，与之对应的value值会直接被替换覆盖，相当于修改
# print(dic)
# dic.setdefault('字母','abc')  #设置默认值，也是在字典中增加，但是如果已经有了key则不起作用
# print(dic)
# dic.setdefault('字母','def') #因为前面已经有了字母key，所以没用
# print(dic)

#   4.22 字典的删除
# dic = {'鸣人':'火影忍者','樱满集':'罪恶王冠','游六花':'中二病'}
# dic.pop('鸣人')   #根据key去删除
# print(dic)

#   4.23字典的查询
# dic = {'鸣人':'火影忍者','樱满集':'罪恶王冠','游六花':'中二病'}
# print(dic["樱满集"])    #如果key不存在程序会报错，当你确定你的key没问题的时候可以用
# print(dic.get('樱满集'))    #如果key不存在 程序返回None，当你不确定你的key时，可以用

#  None  代表空 啥也不是表示没有
# a = None
# print(type(a))

# dic = {
#     '樱满集':'战斗力中上，温柔善良',
# '鸣人':'战斗力高，勇敢义气',
#     '蝶祈':'美丽温柔，人见人爱',
#     '游六花':'可爱甜美，呆呆萌萌'
# }
# name = input('请输入你想了解的动漫人物名字：')
# a = dic.get(name)    #这里必须使用.get（）来查询，不然下面的if就无法进行
# if a is None:
#     print('查无此人')
# else:
#     print('这个人：',a)


#   4.3字典的循环和嵌套
#   4.31字典的循环
# dic = {
#     '樱满集':'战斗力中上，温柔善良',
#     '鸣人':'战斗力高，勇敢义气',
#     '蝶祈':'美丽温柔，人见人爱',
#     '游六花':'可爱甜美，呆呆萌萌'
# }
# for key in dic:          #可以用for循环直接拿到key
#     print(key,dic[key])

# 把所有的key存放到一个列表中
# print(dic.keys())   # 打印dic字典中所有的key
# print(list(dic.keys()))   # 将字典中所有的key放到列表当中并打印
# # 把所有的value存放到一个列表中
# print(dic.values())
# print(list(dic.values()))
# # 直接拿到字典中的key和value
# print(dic.items())     #字典.tems（）中每一个元素是元组
# print(list(dic.items()))

# ※.items()详细理解↓
# dic = {
#     '樱满集':'战斗力中上，温柔善良',
#     '鸣人':'战斗力高，勇敢义气',
#     '蝶祈':'美丽温柔，人见人爱',
#     '游六花':'可爱甜美，呆呆萌萌'
# }
# print(dic.items())   #同时遍历字典中的key和value，将其转化成（key，value）元组
# for item in dic.items():  #甚至可以直接将item换成key，value程序会更简便
#     key,value = item   #这是简便写法【请看下面详细讲解x】，还可以key = item[0]   value = item[1]
#     print(key,value)   #这样循环出来的是把字典中的元素都变成了与之对应的字符串
#
# #  讲解x：
# a, b = (1, 2)     #元组或者列表都可以执行该操作，该操作称为结构（解包 ）
# print(a)
# print(b)


#   4.32字典的嵌套
# wangfeng = {
#     'name' : '汪峰',
#     'age' : '46',
#      'wife' : {
#          'name' : '章子怡',
#          'age' : '36',
# 'zhuli' : {
#     'name' : '张三',
# },
#      },
#      'children' :[
#          {'name' : 'haizi01','age' : 8},
#          {'name': 'haizi02','age' : 10},
#          {'name': 'haizi03','age' : 12}]
# }
#
# #  找汪峰妻子助理的名字
# name = wangfeng['wife']['zhuli']['name']
# print(name)
# #  给汪峰第三个孩子加一岁
# wangfeng['children'][2]['age'] = wangfeng['children'][2]['age'] + 1
# print(wangfeng)


# 字典的补充dic = {
    '樱满集':'战斗力中上，温柔善良',
    '鸣人':'战斗力高，勇敢义气',
    '鸣蝶祈':'美丽温柔，人见人爱',
    '游六花':'可爱甜美，呆呆萌萌'
}
# 将鸣开头的字典里元素删除
y = []
# 为什么不直接在下方for循环直接删除而是单独建立一个列表呢，
# 是因为在for循环当中如果删除，那么会导致顺序错落，被删除后面的元素会自动
# 向前补位，导致数据会漏掉产生bug，字典有这种保护机制会报错，
# 而列表进行这样操作不会报错，会漏掉数据
for x in dic:
    if x.startswith('鸣'):
        y.append(x)
print(y)
for z in y:
    dic.pop(z)
print(dic)

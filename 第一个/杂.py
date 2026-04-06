#※.items()详细理解↓
dic = {
    '樱满集':'战斗力中上，温柔善良',
    '鸣人':'战斗力高，勇敢义气',
    '蝶祈':'美丽温柔，人见人爱',
    '游六花':'可爱甜美，呆呆萌萌'
}
print(dic.items())   #同时遍历字典中的key和value，将其转化成（key，value）元组
for item in dic.items():  #甚至可以直接将item换成key，value程序会更简便
    key,value = item   #这是简便写法【请看下面详细讲解x】，还可以key = item[0]   value = item[1]
    print(key,value)   #这样循环出来的是把字典中的元素都变成了与之对应的字符串
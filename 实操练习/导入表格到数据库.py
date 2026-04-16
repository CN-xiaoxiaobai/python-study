import pandas as pd
from sqlalchemy import create_engine


# 连接MySQL数据库的账号密码...
MYSQL_USER = 'root'
MYSQL_PASSWORD = '123456'
MYSQL_HOST = 'localhost'
MYSQL_PORT = 3306
MYSQL_DB = '实操练习'

# 导入文件的地址
JiChuShuJu = r'x:\实操练习专用\淘宝数据表格\三月商品数据.xlsx'
QuanZhanShuJu = r'x:\实操练习专用\淘宝数据表格\货品全站推广.csv'

# 创建MySQL数据库连接引擎
engine = create_engine(
    f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}?charset=utf8mb4'
)

# 提示进行到这一步了
print('正在导入商品基础数据...')

# 将导入表格和数据库中表列名对应
df_jichushuju = pd.read_excel(JiChuShuJu,sheet_name='data')
df_jichushuju.rename(columns={
    '统计日期':'日期',
    '商品浏览量':'浏览量',
    '商品访客数':'访客数',
    '商品收藏人数':'收藏人数'
}, inplace=True)

# 截取数据库需要的列
need_columns = [
    '日期','店铺名称','商品ID','浏览量','访客数','加购人数','收藏人数',
    '支付人数','支付转化率','客单价','搜索访客数','搜索加购人数',
    '搜索支付金额','推荐访客数','推荐加购人数','推荐支付金额'
]
df_jichushuju = df_jichushuju[need_columns]




# 将表格导入到数据库表格中
df_jichushuju.to_sql(
    name = '商品基础数据表',
    con = engine,
    if_exists = 'append',
    index = False
)

print('正在导入全站推广数据...')

df_quanzhanshuju = pd.read_csv(QuanZhanShuJu,encoding='gbk')
df_quanzhanshuju.rename(columns={
    '主体ID':'商品ID',
    '收藏宝贝数':'总收藏数'
}, inplace=True)

need_columns2 = [
    '日期','商品ID','花费','净成交金额','总成交金额','净实际投产比',
    '实际投产比','展现量','点击量','点击率','平均点击花费',
    '千次展现花费','净成交笔数','总成交笔数','点击转化率',
    '净成交金额占比','总购物车数','总收藏数','直接成交金额',
    '助推展现量','助推带动点击量'

]
df_quanzhanshuju = df_quanzhanshuju[need_columns2]


df_quanzhanshuju.to_sql(
    name='商品全站推广表',
    con=engine,
    if_exists='append',
    index=False
)

print('所有数据导入成功！')
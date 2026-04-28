# -------------------------- 【⚠️ 唯一需要修改的配置区 ⚠️】 --------------------------
# 作用：不懂编码也只需要改这里！所有数据库、文件路径都在这一块修改
# ---------------------------------------------------------------------------------
# 1. MySQL数据库连接配置（修改成你自己的本地数据库信息）
MYSQL_USER = 'root'          # 数据库用户名（默认root，不改就不动）
MYSQL_PASSWORD = '123456'    # 数据库密码（必须改成你自己的MySQL密码）
MYSQL_HOST = 'localhost'     # 数据库地址（本地默认localhost）
MYSQL_PORT = 3306            # 数据库端口（MySQL默认3306，一般不改）
MYSQL_DB = '项目01'        # 数据库名称（必须和你创建的库名一致）

# 2. 本地文件路径配置（修改成你自己的Excel/CSV文件存放路径）
# 商品基础数据Excel文件路径（复制文件地址粘贴到引号内）
JiChuShuJu = r'x:\项目01上传表专用\商品基础数据（记得筛选字段）\2.1-4.26表.xlsx'
# 货品全站推广CSV文件路径（复制文件地址粘贴到引号内）
QuanZhanShuJu = r'x:\项目01上传表专用\全站推广\2_426全站推广数据.csv'
# 关键词推广CSV文件路径（复制文件地址粘贴到引号内）
GuanJianCiShuJu = r'x:\项目01上传表专用\关键词推广\2_426关键词推广数据.csv'
# 商品订单数据Excel文件路径（复制文件地址粘贴到引号内）
DingDanShuJu = r'x:\项目01上传表专用\商品订单（记得筛选字段）\2.1-4.26订单.xlsx'

# 3. 数据库表名配置（一般不需要修改，和你数据库里的表名对应即可）
TABLE_JICHU = '商品基础数据表'             # 基础数据导入的目标表名
TABLE_QUANZHAN = '商品全站推广表'          # 推广数据导入的目标表名
TABLE_GUANJIANCI = '商品关键词推广表'      # 推广数据导入的目标表名
TABLE_DINGDAN = '商品订单详情表'          # 商品订单导入的目标表名
# ---------------------------------------------------------------------------------
# -------------------------- 以下代码无需修改！ --------------------------


# 导入pandas库，用于读取Excel/CSV文件和数据处理
import pandas as pd
# 导入sqlalchemy库，用于连接MySQL数据库
from sqlalchemy import create_engine

# ====================== 1. 创建MySQL数据库连接引擎 ======================
# 拼接数据库连接地址 格式：mysql+pymysql://用户:密码@地址:端口/库名?字符集
engine = create_engine(
    f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}?charset=utf8mb4'
)
# 打印连接成功提示
print("✅ 数据库连接成功！")

# ====================== 2. 导入【商品基础数据】到MySQL ======================
print('\n正在导入商品基础数据...')  # 打印当前执行步骤

# 读取Excel文件
df_jichushuju = pd.read_excel(JiChuShuJu)

df_jichushuju = df_jichushuju.fillna(0)

df_jichushuju['商品ID'] = df_jichushuju['商品ID'].astype(str)

df_jichushuju['统计日期'] = df_jichushuju['统计日期'].astype(str)

# ====================== 核心：去重处理（避免重复导入） ======================
# 读取数据库中已存在的 【日期+商品ID】（唯一标识，重复的依据）
try:
    # SQL查询：获取表中所有已存在的日期和商品ID
    existed_data = pd.read_sql(f"SELECT 统计日期, 商品ID FROM {TABLE_JICHU}", con=engine)
except:
    # 如果数据库表还不存在（第一次运行），则视为无重复数据
    existed_data = pd.DataFrame(columns=['统计日期', '商品ID'])

existed_data['商品ID'] = existed_data['商品ID'].astype(str)
existed_data['统计日期'] = existed_data['统计日期'].astype(str)

# 合并数据，过滤掉【数据库已经存在】的记录，只保留新数据
df_jichushuju = pd.merge(
    df_jichushuju, existed_data,
    on=['统计日期', '商品ID'],  # 按唯一标识匹配
    how='left',  # 左连接：保留所有Excel数据
    indicator=True  # 添加标记列，区分是否在数据库中存在
)
# 过滤出【数据库中不存在】的新数据
df_jichushuju_new = df_jichushuju[df_jichushuju['_merge'] == 'left_only'].drop(columns=['_merge'])

# 判断是否有新数据需要导入
if len(df_jichushuju_new) > 0:
    # 将新数据导入MySQL表
    df_jichushuju_new.to_sql(
        name=TABLE_JICHU,        # 目标表名
        con=engine,             # 数据库连接引擎
        if_exists='append',     # 追加模式：不覆盖原有数据
        index=False             # 不导入pandas的索引列
    )
    print(f"✅ 商品基础数据导入完成！新增 {len(df_jichushuju_new)} 条数据")
else:
    print("ℹ️ 商品基础数据：数据库中已存在全部数据，无新数据导入")

# ====================== 3. 导入【全站推广数据】到MySQL ======================
print('\n正在导入全站推广数据...')

# 读取CSV文件，指定编码为gbk（兼容中文）
df_quanzhanshuju = pd.read_csv(QuanZhanShuJu, encoding='gbk')

df_quanzhanshuju['主体ID'] = df_quanzhanshuju['主体ID'].astype(str)
df_quanzhanshuju['日期'] = df_quanzhanshuju['日期'].astype(str)


# ====================== 核心：去重处理（避免重复导入） ======================
# 读取数据库中已存在的 【日期+商品ID】
try:
    existed_data2 = pd.read_sql(f"SELECT 日期, 主体ID FROM {TABLE_QUANZHAN}", con=engine)
except:
    existed_data2 = pd.DataFrame(columns=['日期', '主体ID'])

existed_data2['主体ID'] = existed_data2['主体ID'].astype(str)
existed_data2['日期'] = existed_data2['日期'].astype(str)

# 过滤重复数据
df_quanzhanshuju = pd.merge(
    df_quanzhanshuju, existed_data2,
    on=['日期', '主体ID'],
    how='left',
    indicator=True
)
df_quanzhanshuju_new = df_quanzhanshuju[df_quanzhanshuju['_merge'] == 'left_only'].drop(columns=['_merge'])

# 判断并导入新数据
if len(df_quanzhanshuju_new) > 0:
    df_quanzhanshuju_new.to_sql(
        name=TABLE_QUANZHAN,
        con=engine,
        if_exists='append',
        index=False
    )
    print(f"✅ 全站推广数据导入完成！新增 {len(df_quanzhanshuju_new)} 条数据")
else:
    print("ℹ️ 全站推广数据：数据库中已存在全部数据，无新数据导入")

# ====================== 4. 导入【关键词推广数据】到MySQL ======================
print('\n正在导入关键词推广数据...')

# 读取CSV文件，指定编码为gbk（兼容中文）
df_guanjianci = pd.read_csv(GuanJianCiShuJu, encoding='gbk')

df_guanjianci['主体ID'] = df_guanjianci['主体ID'].astype(str)
df_guanjianci['日期'] = df_guanjianci['日期'].astype(str)

# ====================== 核心：去重处理（避免重复导入） ======================
# 读取数据库中已存在的 【日期+主体ID】（唯一标识，重复的依据）
try:
    existed_data3 = pd.read_sql(f"SELECT 日期, 主体ID FROM {TABLE_GUANJIANCI}", con=engine)
except:
    existed_data3 = pd.DataFrame(columns=['日期', '主体ID'])

existed_data3['主体ID'] = existed_data3['主体ID'].astype(str)
existed_data3['日期'] = existed_data3['日期'].astype(str)


# 过滤重复数据
df_guanjianci = pd.merge(
    df_guanjianci, existed_data3,
    on=['日期', '主体ID'],
    how='left',
    indicator=True
)
df_guanjianci_new = df_guanjianci[df_guanjianci['_merge'] == 'left_only'].drop(columns=['_merge'])

# 判断并导入新数据
if len(df_guanjianci_new) > 0:
    df_guanjianci_new.to_sql(
        name=TABLE_GUANJIANCI,
        con=engine,
        if_exists='append',
        index=False
    )
    print(f"✅ 关键词推广数据导入完成！新增 {len(df_guanjianci_new)} 条数据")
else:
    print("ℹ️ 关键词推广数据：数据库中已存在全部数据，无新数据导入")

# ====================== 5. 导入【商品订单数据】到MySQL ======================
print('\n正在导入商品订单数据...')

# 读取Excel文件
df_dingdan = pd.read_excel(DingDanShuJu)

df_dingdan['商家编码'] = df_dingdan['商家编码'].fillna('没填编码')
df_dingdan['应发货时间'] = df_dingdan['应发货时间'].str.replace('前', '')
df_dingdan['退款金额'] = df_dingdan['退款金额'].replace('无退款申请', 0).astype(float)
df_dingdan['子订单编号'] = df_dingdan['子订单编号'].astype(str)

# ====================== 核心：去重处理（避免重复导入） ======================
# 订单数据用【订单编号】唯一去重（订单编号不会重复，最精准）
try:
    existed_data4 = pd.read_sql(f"SELECT 子订单编号 FROM {TABLE_DINGDAN}", con=engine)
except:
    existed_data4 = pd.DataFrame(columns=['子订单编号'])

existed_data4['子订单编号'] = existed_data4['子订单编号'].astype(str)


# 过滤重复数据
df_dingdan = pd.merge(
    df_dingdan, existed_data4,
    on=['子订单编号'],
    how='left',
    indicator=True
)
df_dingdan_new = df_dingdan[df_dingdan['_merge'] == 'left_only'].drop(columns=['_merge'])

# 判断并导入新数据
if len(df_dingdan_new) > 0:
    df_dingdan_new.to_sql(
        name=TABLE_DINGDAN,
        con=engine,
        if_exists='append',
        index=False
    )
    print(f"✅ 商品订单数据导入完成！新增 {len(df_dingdan_new)} 条数据")
else:
    print("ℹ️ 商品订单数据：数据库中已存在全部数据，无新数据导入")

# ====================== 最终完成提示 ======================
print('\n🎉 所有4类数据处理完毕！')
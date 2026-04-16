import pandas as pd
from sqlalchemy import create_engine

# ==============【查询入口】==============
ShangPinID = '948888550217'
StartDate = '2026-03-21'
EndDate = '2026-03-28'
#======================================

engine = create_engine('mysql://root:123456@localhost:3306/实操练习?charset=utf8mb4')

sql_daily = f'''
SELECT 
    日期,
    浏览量,
    访客数,
    加购人数,
    收藏人数,
    支付人数,
    支付转化率
FROM 商品基础数据表
WHERE
    商品ID = '{ShangPinID}'
    AND 日期 BETWEEN '{StartDate}' AND '{EndDate}'
ORDER BY 日期 ASC;
'''

df_daily = pd.read_sql(sql_daily, engine)
print('='*80)
print(f'商品ID:{ShangPinID} | 时间段：{StartDate} ~ {EndDate}')
print('='*80)
print(df_daily.to_string(index=False))
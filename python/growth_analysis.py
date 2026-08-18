import pandas as pd
import numpy as np

from db_config import engine
from pathlib import Path
#数据连接
df = pd.read_sql("SELECT * FROM sales", engine)
df['order_date'] = pd.to_datetime(df['order_date'])

# 新增时间字段
df['year'] = df['order_date'].dt.year
df['year_month'] = df['order_date'].dt.to_period('M').astype(str)

# ---------------------- 1. 年度同比 ----------------------
year_agg = df.groupby('year').agg(
    total_sales=('sales', 'sum'),
    total_profit=('profit', 'sum')
).reset_index()

year_agg['profit_margin_pct'] = round((year_agg['total_profit'] / year_agg['total_sales']) * 100, 2)
year_agg['sales_yoy'] = round(year_agg['total_sales'].pct_change() * 100, 2)
year_agg['profit_yoy'] = round(year_agg['total_profit'].pct_change() * 100, 2)

print("===== 年度大盘同比增长分析 =====")
print(year_agg)

# ---------------------- 2. 月度环比+同比【修复版】 ----------------------
month_agg = df.groupby('year_month').agg(
    sales=('sales', 'sum'),
    profit=('profit', 'sum')
).reset_index()

# 环比
month_agg['sales_mom'] = round(month_agg['sales'].pct_change() * 100, 2)
month_agg['profit_mom'] = round(month_agg['profit'].pct_change() * 100, 2)

# 构造去年同期映射表，改名避免冲突
last_year_data = month_agg.copy()
last_year_data['ym_last_year'] = (
    pd.to_datetime(last_year_data['year_month'])
    + pd.DateOffset(years=1)
).dt.strftime('%Y-%m')
last_year_data = last_year_data.rename(columns={
    'sales': 'last_year_sales',
    'profit': 'last_year_profit'
})[['ym_last_year', 'last_year_sales', 'last_year_profit']]

# 左连接匹配去年同月
month_agg = pd.merge(
    month_agg,
    last_year_data,
    left_on='year_month',
    right_on='ym_last_year',
    how='left'
)

# 计算月度同比
month_agg['sales_yoy_month'] = round(((month_agg['sales'] - month_agg['last_year_sales']) / month_agg['last_year_sales']) * 100, 2)
month_agg['profit_yoy_month'] = round(((month_agg['profit'] - month_agg['last_year_profit']) / month_agg['last_year_profit']) * 100, 2)

# 选取输出字段（year_month 现在存在不会报错）
month_output = month_agg[['year_month','sales','profit','sales_mom','profit_mom','sales_yoy_month','profit_yoy_month']]
print("\n===== 月度环比+月度同比增长分析（前10行预览） =====")
print(month_output.head(10))

# ---------------------- 3. 分品类年度同比 ----------------------
cat_year_agg = df.groupby(['year','category']).agg(
    cat_sales=('sales','sum'),
    cat_profit=('profit','sum')
).reset_index()
cat_year_agg['cat_margin'] = round((cat_year_agg['cat_profit'] / cat_year_agg['cat_sales']) * 100,2)
cat_year_agg['cat_sales_yoy'] = cat_year_agg.groupby('category')['cat_sales'].pct_change() * 100
cat_year_agg['cat_profit_yoy'] = cat_year_agg.groupby('category')['cat_profit'].pct_change() * 100
cat_year_agg[['cat_sales_yoy','cat_profit_yoy']] = cat_year_agg[['cat_sales_yoy','cat_profit_yoy']].round(2)

print("\n===== 各品类年度同比增长 =====")
print(cat_year_agg)

# 导出文件
# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 结果目录
RESULT_DIR = BASE_DIR / "results"
RESULT_DIR.mkdir(exist_ok=True)

# 导出文件
year_agg.to_csv(
    RESULT_DIR / "year_growth_yoy.csv",
    index=False,
    encoding="utf-8-sig"
)

month_output.to_csv(
    RESULT_DIR / "month_growth_mom_yoy.csv",
    index=False,
    encoding="utf-8-sig"
)

cat_year_agg.to_csv(
    RESULT_DIR / "category_year_yoy.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n同比环比数据已全部导出到 results/ 文件夹")
# ==============================
# 4. 写入 MySQL
# ==============================

year_agg.to_sql(
    'year_growth_yoy',
    engine,
    if_exists='replace',
    index=False
)

month_output.to_sql(
    'month_growth_mom_yoy',
    engine,
    if_exists='replace',
    index=False
)

cat_year_agg.to_sql(
    'category_year_yoy',
    engine,
    if_exists='replace',
    index=False
)

print("\n同比环比数据已成功写入 MySQL！")

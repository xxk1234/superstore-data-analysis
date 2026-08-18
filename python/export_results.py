import pandas as pd
from pathlib import Path

from db_config import engine

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 读取清洗后的数据
data_path = BASE_DIR / "data" / "SuperStore_Orders_Cleaned.csv"

df_clean = pd.read_csv(data_path)

# 转换日期格式
df_clean['order_date'] = pd.to_datetime(df_clean['order_date'])
df_clean['ship_date'] = pd.to_datetime(df_clean['ship_date'])

# 写入 MySQL
df_clean.to_sql('sales', engine, if_exists='replace', index=False)

print(pd.read_sql("SELECT COUNT(*) FROM sales", engine))
print("导入完成！")
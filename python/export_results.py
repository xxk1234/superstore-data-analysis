import pandas as pd

from db_config import engine

df_clean = pd.read_csv(r'E:\python\Superstore_Data_Analysis\data\SuperStore_Orders_Cleaned.csv')

# 用正确的列名
df_clean['order_date'] = pd.to_datetime(df_clean['order_date'])
df_clean['ship_date'] = pd.to_datetime(df_clean['ship_date'])
df_clean.to_sql('sales', engine, if_exists='replace', index=False)

print(pd.read_sql("SELECT COUNT(*) FROM sales", engine))
print("导入完成！")
import pandas as pd
import numpy as np
from pathlib import Path
from db_config import engine

# 连接数据库

# 读取数据
df = pd.read_sql("SELECT * FROM sales", engine)
df['order_date'] = pd.to_datetime(df['order_date'])

# ========== 计算 RFM ==========
# R: 最近一次购买距今天数（用数据中最大日期作为参考点）
snapshot_date = df['order_date'].max() + pd.Timedelta(days=1)

rfm = df.groupby('customer_name').agg({
    'order_date': lambda x: (snapshot_date - x.max()).days,  # Recency
    'order_id': 'nunique',                                   # Frequency
    'sales': 'sum'                                           # Monetary
}).rename(columns={
    'order_date': 'Recency',
    'order_id': 'Frequency',
    'sales': 'Monetary'
}).reset_index()

# ========== 打分（1-5分）==========
# R越小越好（最近买过），所以倒序打分
rfm['R_score'] = pd.qcut(rfm['Recency'], 5, labels=[5, 4, 3, 2, 1]).astype(int)
# F和M越大越好，正序打分，用rank处理重复值
rfm['F_score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm['M_score'] = pd.qcut(rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5]).astype(int)

# RFM总分
rfm['RFM_total'] = rfm['R_score'] + rfm['F_score'] + rfm['M_score']

# ========== 客户分层 ==========
def customer_segment(row):
    r, f, m = row['R_score'], row['F_score'], row['M_score']
    if r >= 4 and f >= 4 and m >= 4:
        return 'High‑Value Customers'
    elif r >= 4 and f <= 2:
        return 'New Customers'
    elif r <= 2 and f >= 4 and m >= 4:
        return 'At‑Risk High‑Value Customers'
    elif r <= 2 and f <= 2:
        return 'Churned Customers'
    elif f >= 3 and m >= 3:
        return 'Developing Customers'
    else:
        return 'General Customers'

rfm['segment'] = rfm.apply(customer_segment, axis=1)

# ========== 输出结果 ==========
print("=" * 50)
print("客户分层统计：")
print(rfm['segment'].value_counts())
print("\n各分层的平均RFM值：")
print(rfm.groupby('segment')[['Recency', 'Frequency', 'Monetary']].mean().round(2))

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 结果目录
RESULT_DIR = BASE_DIR / "results"
RESULT_DIR.mkdir(exist_ok=True)

# 保存结果
output_path = RESULT_DIR / "rfm_result.csv"

rfm.to_csv(
    output_path,
    index=False,
    encoding='utf-8-sig'
)

print(f"\nRFM结果已保存到 {output_path}")
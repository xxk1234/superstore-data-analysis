import pandas as pd
from db_config import engine

# ========== 1. 把RFM结果导入MySQL，方便Power BI用 ==========
rfm = pd.read_csv(r'E:\python\Superstore_Data_Analysis\rfm_result.csv')
rfm.to_sql('rfm_customers', engine, if_exists='replace', index=False)
print("✓ RFM结果已存入数据库表 rfm_customers")

# ========== 2. 亏损原因交叉分析 ==========
loss_analysis = pd.read_sql("""
    SELECT
        category,
        sub_category,
        CASE
            WHEN discount = 0 THEN '0%%'
            WHEN discount <= 0.2 THEN '1%%-20%%'
            WHEN discount <= 0.4 THEN '21%%-40%%'
            ELSE '40%%以上'
        END AS discount_range,
        region,
        COUNT(*) AS order_count,
        ROUND(SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END)/COUNT(*)*100, 2) AS loss_rate_pct,
        ROUND(AVG(profit), 2) AS avg_profit,
        ROUND(SUM(profit), 2) AS total_profit
    FROM sales
    GROUP BY category, sub_category, discount_range, region
    HAVING COUNT(*) >= 10
    ORDER BY loss_rate_pct DESC
    LIMIT 30
""", engine)
print("\n亏损率最高的组合（前10）：")
print(loss_analysis.head(10).to_string(index=False))

# 保存
loss_analysis.to_csv(r'E:\python\Superstore_Data_Analysis\loss_analysis.csv', index=False, encoding='utf-8-sig')
loss_analysis.to_sql('loss_analysis', engine, if_exists='replace', index=False)
print("\n✓ 亏损分析结果已保存")

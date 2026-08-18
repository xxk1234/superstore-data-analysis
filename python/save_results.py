import pandas as pd
from db_config import engine
import numpy as np
from pathlib import Path

# 10个问题的SQL查询
queries = {
    'Q1_年度增长': """
        SELECT year,
               ROUND(SUM(sales), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_profit,
               ROUND(SUM(profit)/SUM(sales)*100, 2) AS profit_margin_pct
        FROM sales
        GROUP BY year
        ORDER BY year
    """,
    'Q2_品类利润': """
        SELECT category,
               ROUND(SUM(sales), 2) AS sales,
               ROUND(SUM(profit), 2) AS profit,
               ROUND(SUM(profit)/SUM(sales)*100, 2) AS profit_margin_pct
        FROM sales
        GROUP BY category
        ORDER BY profit DESC
    """,
    'Q3_高销低利产品': """
        SELECT product_name, sub_category,
               ROUND(SUM(sales), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_profit,
               ROUND(SUM(profit)/SUM(sales)*100, 2) AS profit_margin_pct
        FROM sales
        GROUP BY product_name, sub_category
        HAVING SUM(sales) > 10000
        ORDER BY profit_margin_pct ASC
        LIMIT 20
    """,
    'Q4_地区高销低利': """
        SELECT region, market,
               ROUND(SUM(sales), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_profit,
               ROUND(SUM(profit)/SUM(sales)*100, 2) AS profit_margin_pct
        FROM sales
        GROUP BY region, market
        ORDER BY total_sales DESC
    """,
    'Q5_折扣盈利关系': """
        SELECT
          CASE
            WHEN discount = 0 THEN '0%%'
            WHEN discount <= 0.2 THEN '1%%-20%%'
            WHEN discount <= 0.4 THEN '21%%-40%%'
            ELSE '40%%以上'
          END AS discount_range,
          COUNT(*) AS order_count,
          ROUND(SUM(sales), 2) AS total_sales,
          ROUND(SUM(profit), 2) AS total_profit,
          ROUND(AVG(profit/sales)*100, 2) AS avg_margin_pct
        FROM sales
        GROUP BY discount_range
        ORDER BY discount_range
    """,
    'Q6_客户利润贡献': """
        SELECT customer_name, segment,
               COUNT(DISTINCT order_id) AS order_count,
               ROUND(SUM(sales), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_profit
        FROM sales
        GROUP BY customer_name, segment
        ORDER BY total_profit DESC
        LIMIT 20
    """,
    'Q7_亏损产品': """
        SELECT product_name, sub_category, category,
               COUNT(*) AS order_count,
               ROUND(SUM(sales), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_loss
        FROM sales
        GROUP BY product_name, sub_category, category
        HAVING SUM(profit) < 0
        ORDER BY total_loss ASC
        LIMIT 20
    """,
    'Q8_配送方式影响': """
        SELECT ship_mode, order_priority,
               COUNT(*) AS order_count,
               ROUND(AVG(shipping_days), 1) AS avg_shipping_days,
               ROUND(AVG(shipping_cost), 2) AS avg_shipping_cost,
               ROUND(SUM(sales), 2) AS total_sales,
               ROUND(SUM(profit), 2) AS total_profit,
               ROUND(SUM(profit)/SUM(sales)*100, 2) AS profit_margin_pct
        FROM sales
        GROUP BY ship_mode, order_priority
        ORDER BY ship_mode, avg_shipping_days
    """,
    'Q9_月度趋势': """
        SELECT `year_month`,
               ROUND(SUM(sales), 2) AS sales,
               ROUND(SUM(profit), 2) AS profit
        FROM sales
        GROUP BY `year_month`
        ORDER BY `year_month`
    """,
    'Q10_亏损地区': """
        SELECT market, region,
               COUNT(*) AS total_orders,
               SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) AS loss_orders,
               ROUND(SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END)/COUNT(*)*100, 2) AS loss_rate_pct,
               ROUND(SUM(profit), 2) AS total_profit
        FROM sales
        GROUP BY market, region
        ORDER BY loss_rate_pct DESC
    """
}

# 保存到Excel，每个问题一个sheet
# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 结果目录
RESULT_DIR = BASE_DIR / "results"
RESULT_DIR.mkdir(exist_ok=True)

# 输出 Excel 文件
output_path = RESULT_DIR / "analysis_results.xlsx"

with pd.ExcelWriter(output_path) as writer:
    for sheet_name, sql in queries.items():
        df = pd.read_sql(sql, engine)
        df.to_excel(writer, sheet_name=sheet_name, index=False)
        print(f"✓ {sheet_name}: {len(df)} 行")

print(f"\n全部保存完成！文件位置: {output_path}")
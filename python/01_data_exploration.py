
import pandas as pd

# ==================================================
# 1. 读取数据
# ==================================================

df = pd.read_csv(
    "../data/SuperStore_Orders.csv",
    encoding="latin1"
)

print("=" * 60)
print("数据基本信息")
print("=" * 60)

print("数据规模：", df.shape)
print("\n字段：")
print(df.columns.tolist())

# ==================================================
# 2. 数据类型检查
# ==================================================

print("\n" + "=" * 60)
print("数据类型")
print("=" * 60)

print(df.dtypes)

# ==================================================
# 3. 转换数据类型
# ==================================================

# ==================================================
# Sales 数据清洗
# ==================================================

df["sales"] = (
    df["sales"]
    .str.replace(",", "", regex=False)
    .astype(float)
)

print("Sales 数据类型：", df["sales"].dtype)
print("Sales 缺失值：", df["sales"].isnull().sum())

print("\nSales 描述性统计：")
print(df["sales"].describe())

print("\nSales < 0：", (df["sales"] < 0).sum())
print("Sales = 0：", (df["sales"] == 0).sum())
zero_sales = df[df["sales"] == 0]

print(zero_sales.T)
# 日期
df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="%d-%m-%Y"
)

df["ship_date"] = pd.to_datetime(
    df["ship_date"],
    format="%d-%m-%Y"
)

# ==================================================
# 4. 缺失值检查
# ==================================================

print("\n" + "=" * 60)
print("缺失值检查")
print("=" * 60)

print(df.isnull().sum())

# ==================================================
# 5. 重复值检查
# ==================================================

print("\n" + "=" * 60)
print("重复值检查")
print("=" * 60)

print(
    "完全重复行数：",
    df.duplicated().sum()
)

# ==================================================
# 6. 数值变量统计
# ==================================================

print("\n" + "=" * 60)
print("数值变量统计")
print("=" * 60)

numeric_cols = [
    "sales",
    "quantity",
    "discount",
    "profit",
    "shipping_cost"
]

print(df[numeric_cols].describe())

# ==================================================
# 7. 异常值检查
# ==================================================

print("\n" + "=" * 60)
print("异常值检查")
print("=" * 60)

print("Sales < 0:",(df["sales"] < 0).sum())
print("Sales == 0:", (df["sales"] == 0).sum())

print(
    "Quantity <= 0:",
    (df["quantity"] <= 0).sum()
)

print(
    "Discount < 0:",
    (df["discount"] < 0).sum()
)

print(
    "Discount > 1:",
    (df["discount"] > 1).sum()
)

print(
    "Profit < 0:",
    (df["profit"] < 0).sum()
)

print(
    df[
        [
            "sales",
            "quantity",
            "discount",
            "profit",
            "shipping_cost"
        ]
    ].corr()
)
# ==================================================
# 8. 日期范围
# ==================================================

print("\n" + "=" * 60)
print("日期范围")
print("=" * 60)

print(
    "订单日期：",
    df["order_date"].min(),
    "→",
    df["order_date"].max()
)

print(
    "发货日期：",
    df["ship_date"].min(),
    "→",
    df["ship_date"].max()
)

# ==================================================
# 9. 创建分析变量
# ==================================================

# 配送时间
df["shipping_days"] = (
    df["ship_date"] -
    df["order_date"]
).dt.days

# 利润率
df["profit_margin"] = (
    df["profit"] /
    df["sales"]
)

# 月份
df["month"] = (
    df["order_date"].dt.month
)

# 季度
df["quarter"] = (
    df["order_date"].dt.quarter
)

# 年月
df["year_month"] = (
    df["order_date"]
    .dt.to_period("M")
    .astype(str)
)

# ==================================================
# 10. 年度销售与利润
# ==================================================

annual_summary = (
    df.groupby("year")
      .agg(
          sales=("sales", "sum"),
          profit=("profit", "sum")
      )
)

annual_summary["profit_margin"] = (
    annual_summary["profit"] /
    annual_summary["sales"]
)

print("\n" + "=" * 60)
print("年度经营情况")
print("=" * 60)

print(annual_summary)

# ==================================================
# 11. Category 分析
# ==================================================

category_summary = (
    df.groupby("category")
      .agg(
          sales=("sales", "sum"),
          profit=("profit", "sum"),
          quantity=("quantity", "sum")
      )
)

category_summary["profit_margin"] = (
    category_summary["profit"] /
    category_summary["sales"]
)

print("\n" + "=" * 60)
print("Category 分析")
print("=" * 60)

print(
    category_summary.sort_values(
        "profit",
        ascending=False
    )
)

# ==================================================
# 12. Region 分析
# ==================================================

region_summary = (
    df.groupby("region")
      .agg(
          sales=("sales", "sum"),
          profit=("profit", "sum")
      )
)

region_summary["profit_margin"] = (
    region_summary["profit"] /
    region_summary["sales"]
)

print("\n" + "=" * 60)
print("Region 分析")
print("=" * 60)

print(
    region_summary.sort_values(
        "profit",
        ascending=False
    )
)

# ==================================================
# 13. 数据逻辑检查
# ==================================================

# 日期逻辑
invalid_shipping = df[
    df["ship_date"] < df["order_date"]
]

print(
    "发货日期早于订单日期：",
    len(invalid_shipping)
)

# 配送时间
df["shipping_days"] = (
    df["ship_date"] -
    df["order_date"]
).dt.days

print("\n配送时间统计：")
print(df["shipping_days"].describe())

print(
    "配送天数 < 0：",
    (df["shipping_days"] < 0).sum()
)

# ==================================================
# 14. 利润率检查
# ==================================================

df["profit_margin"] = (
    df["profit"] /
    df["sales"].replace(0, pd.NA)
)

print("\nProfit Margin:")
print(df["profit_margin"].describe())

print(
    "\nProfit Margin 缺失值：",
    df["profit_margin"].isna().sum()
)
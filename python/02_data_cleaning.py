import pandas as pd


# =========================================================
# 1. 读取原始数据
# =========================================================

input_path = "../data/SuperStore_Orders.csv"
output_path = "../data/SuperStore_Orders_Cleaned.csv"

df = pd.read_csv(
    input_path,
    encoding="latin1"
)

print("=" * 60)
print("原始数据")
print("=" * 60)

print("数据规模：", df.shape)


# =========================================================
# 2. 清洗 Sales
# =========================================================

df["sales"] = (
    df["sales"]
    .str.replace(",", "", regex=False)
    .astype(float)
)


# =========================================================
# 3. 日期转换
# =========================================================

df["order_date"] = pd.to_datetime(
    df["order_date"],
    dayfirst=True
)

df["ship_date"] = pd.to_datetime(
    df["ship_date"],
    dayfirst=True
)


# =========================================================
# 4. 创建配送时间
# =========================================================

df["shipping_days"] = (
    df["ship_date"] -
    df["order_date"]
).dt.days


# =========================================================
# 5. 创建利润率
# =========================================================

df["profit_margin"] = (
    df["profit"] /
    df["sales"].replace(0, pd.NA)
)


# =========================================================
# 6. 创建订单月份
# =========================================================

df["order_month"] = (
    df["order_date"]
    .dt.month
)


# =========================================================
# 7. 创建订单季度
# =========================================================

df["order_quarter"] = (
    df["order_date"]
    .dt.quarter
)


# =========================================================
# 8. 创建年份-月份
# =========================================================

df["year_month"] = (
    df["order_date"]
    .dt.to_period("M")
    .astype(str)
)


# =========================================================
# 9. 数据质量检查
# =========================================================

print("\n" + "=" * 60)
print("清洗后数据质量")
print("=" * 60)

print("数据规模：", df.shape)

print(
    "Sales 缺失值：",
    df["sales"].isnull().sum()
)

print(
    "Order Date 缺失值：",
    df["order_date"].isnull().sum()
)

print(
    "Ship Date 缺失值：",
    df["ship_date"].isnull().sum()
)

print(
    "Shipping Days < 0：",
    (df["shipping_days"] < 0).sum()
)

print(
    "Sales < 0：",
    (df["sales"] < 0).sum()
)

print(
    "Quantity <= 0：",
    (df["quantity"] <= 0).sum()
)

print(
    "Discount < 0：",
    (df["discount"] < 0).sum()
)

print(
    "Discount > 1：",
    (df["discount"] > 1).sum()
)


# =========================================================
# 10. 保存清洗后的数据
# =========================================================

df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\n" + "=" * 60)
print("数据清洗完成")
print("=" * 60)

print("输出文件：", output_path)
print("最终数据规模：", df.shape)

df.to_csv(
    "../data/SuperStore_Orders_Cleaned.csv",
    index=False,
    encoding="utf-8"
)
print(df.columns.tolist())
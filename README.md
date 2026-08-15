# Global Superstore Sales & Profitability Analysis

> An end-to-end business analytics project using **Python, MySQL/SQL, RFM and Power BI** to analyze sales performance, profitability, product performance and customer value.

---

## 1. Project Overview

This project analyzes the Global Superstore transaction dataset through a complete data-analysis workflow:

**Raw Data → Python Data Cleaning → MySQL → SQL Business Analysis → RFM Customer Segmentation → Power BI Dashboard**

The project contains:

- **51,290 transaction records**
- **21 original fields**
- **26 fields after Python feature engineering**
- **795 customers** in the RFM analysis
- **10 core SQL business questions**
- **3-page Power BI interactive dashboard**

The analysis focuses on four major business dimensions:

1. **Sales & Growth**
2. **Product & Profitability**
3. **Customer Value & RFM**
4. **Loss Diagnosis & Operational Performance**

---

## 2. Business Objectives

The project is designed to answer the following business questions:

1. How do annual sales, profit and profit margin change over time?
2. Which product categories generate the most sales and profit?
3. Which products have relatively high sales but weak or negative profitability?
4. Which regions have high sales but comparatively low profit margins?
5. How does discount level relate to profitability?
6. Which customers contribute the most profit?
7. Which products generate the largest losses?
8. How do shipping mode and order priority relate to shipping time, shipping cost and profitability?
9. What are the monthly sales and profit trends?
10. Which market-region combinations have the highest loss rates?

The project further extends the analysis with:

- Annual YoY growth
- Monthly MoM and YoY growth
- Category-level YoY growth
- RFM customer segmentation
- Cross-dimensional loss diagnosis

---

## 3. Dataset

The project uses the **Superstore Orders** dataset included in the repository.

### Original dataset

- Records: **51,290**
- Fields: **21**

Main fields include:

| Field | Description |
|---|---|
| `order_id` | Order identifier |
| `order_date` | Order date |
| `ship_date` | Ship date |
| `ship_mode` | Shipping method |
| `customer_name` | Customer |
| `segment` | Customer segment |
| `state` | State / province |
| `country` | Country |
| `market` | Market |
| `region` | Region |
| `product_id` | Product identifier |
| `category` | Product category |
| `sub_category` | Product sub-category |
| `product_name` | Product name |
| `sales` | Sales amount |
| `quantity` | Quantity |
| `discount` | Discount |
| `profit` | Profit |
| `shipping_cost` | Shipping cost |
| `order_priority` | Order priority |
| `year` | Order year |

---

## 4. Data Cleaning with Python

Python/Pandas was used to inspect and clean the raw transaction data.

### Main cleaning steps

- Read the raw CSV using the required encoding.
- Converted `sales` from formatted text to numeric values by removing thousands separators.
- Converted `order_date` and `ship_date` to datetime.
- Checked missing values.
- Checked duplicated rows.
- Checked abnormal values in sales, quantity, discount and profit.
- Calculated shipping duration.
- Calculated profit margin.
- Extracted order month and quarter.
- Created a `year_month` field for monthly analysis.

### Feature engineering

The cleaned dataset adds the following analytical fields:

- `shipping_days`
- `profit_margin`
- `order_month`
- `order_quarter`
- `year_month`

The cleaned dataset contains **51,290 records and 26 fields**.

### Data-quality handling

The raw data contains one transaction with zero sales and negative profit. The record was retained because it is a complete transaction record. Its profit margin is treated as undefined when sales are zero.

---

## 5. MySQL Database & Data Import

The cleaned CSV is loaded into MySQL and stored in the `sales` table.

The project also creates analysis tables for:

- `year_growth_yoy`
- `month_growth_mom_yoy`
- `category_year_yoy`
- `rfm_customers`
- `loss_analysis`

Python uses SQLAlchemy/PyMySQL to connect Python analysis scripts with the MySQL database.

### Database workflow

```text
SuperStore_Orders_Cleaned.csv
            ↓
        MySQL
            ↓
       sales table
            ↓
     SQL business analysis
            ↓
Power BI / CSV / Excel outputs
```

> **Security:** database credentials in the Python scripts are local-development credentials. Before publishing the repository, replace hard-coded credentials with environment variables or a local configuration file excluded by `.gitignore`.

---

## 6. SQL Business Analysis

The project contains **10 core SQL analysis questions**. The results are stored in `analysis_results.xlsx`, with one worksheet for each question.

### Q1 — Annual Growth

Calculates:

- Total sales
- Total profit
- Profit margin
- Annual performance

### Q2 — Category Profitability

Compares:

- Sales
- Profit
- Profit margin

across Technology, Office Supplies and Furniture.

### Q3 — High-Sales / Low-Profit Products

Identifies products with:

- Total sales above 10,000
- Relatively weak profit margins

This helps locate products that generate revenue but fail to generate corresponding profit.

### Q4 — Regional High-Sales / Low-Profit Analysis

Compares sales and profitability across region-market combinations.

### Q5 — Discount & Profitability

Groups transactions into:

- `0%`
- `1%-20%`
- `21%-40%`
- `40%以上`

and compares sales, profit and average profit margin.

### Q6 — Customer Profit Contribution

Ranks customers according to:

- Order count
- Total sales
- Total profit

### Q7 — Loss-Making Products

Identifies products with negative total profit and ranks them by total loss.

### Q8 — Shipping Performance

Analyzes:

- Shipping mode
- Order priority
- Order count
- Average shipping days
- Average shipping cost
- Sales
- Profit
- Profit margin

### Q9 — Monthly Trend

Calculates monthly sales and profit from 2011 to 2014.

### Q10 — Regional Loss Rate

Calculates:

- Total orders
- Loss orders
- Loss rate
- Total profit

for each market-region combination.

---

## 7. Growth Analysis

The project performs both annual and monthly growth analysis.

### Annual YoY

| Year | Sales | Profit | Profit Margin | Sales YoY | Profit YoY |
|---|---:|---:|---:|---:|---:|
| 2011 | 2.26M | 0.25M | 11.02% | — | — |
| 2012 | 2.68M | 0.31M | 11.48% | 18.50% | 23.49% |
| 2013 | 3.41M | 0.41M | 11.99% | 27.20% | 32.89% |
| 2014 | 4.30M | 0.50M | 11.72% | 26.25% | 23.41% |

The data shows sustained growth from 2011 to 2014.

### Monthly Growth

The project calculates:

- Sales MoM
- Profit MoM
- Sales YoY by month
- Profit YoY by month

The resulting table contains **48 monthly observations**.

### Category YoY

Category-level growth is also calculated for:

- Furniture
- Office Supplies
- Technology

with both sales YoY and profit YoY.

---

## 8. Product & Profitability Findings

### Category performance

| Category | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Technology | 4.74M | 0.66M | 13.99% |
| Office Supplies | 3.79M | 0.52M | 13.69% |
| Furniture | 4.11M | 0.29M | 6.98% |

**Technology** has the highest sales and profit among the three categories.

**Furniture** has a noticeably lower profit margin despite substantial sales, making it an important area for further profitability analysis.

### High-sales / low-profit products

The SQL analysis identifies products with sales above 10,000 but weak profitability.

Examples include:

- Cubify CubeX 3D Printer Double Head Print
- Bevis Computer Table, Fully Assembled
- Lexmark MX611dhe Monochrome Laser Printer
- Motorola Smart Phone, Cordless

The Cubify CubeX 3D Printer Double Head Print has total sales of **11,100** but total profit of **-8,879.97**, corresponding to a **-80.00% profit margin**.

---

## 9. Discount & Profitability Findings

The discount analysis shows a clear profitability difference across discount levels:

| Discount Range | Sales | Profit | Average Margin |
|---|---:|---:|---:|
| 0% | 6.99M | 1.77M | 26.48% |
| 1%-20% | 3.72M | 0.51M | 15.21% |
| 21%-40% | 1.08M | -0.19M | -20.01% |
| 40%+ | 0.85M | -0.63M | -86.97% |

In this dataset, higher discount ranges are associated with substantially weaker profitability.

The result suggests that discount policy is an important profitability-control variable and should be analyzed together with product and regional characteristics.

---

## 10. Regional Performance & Loss Diagnosis

### Regional profitability

Among the analyzed region-market combinations:

- Central / EU: **1.72M sales**, **12.53% margin**
- Oceania / APAC: **1.10M sales**, **11.06% margin**
- Southeast Asia / APAC: **0.88M sales**, **2.02% margin**
- North Asia / APAC: **0.85M sales**, **19.52% margin**

Southeast Asia is notable because it combines relatively high sales with a much lower profit margin.

### Loss rate

The highest loss rate is observed in:

**APAC — Southeast Asia: 53.31%**

It has:

- 3,129 orders
- 1,668 loss orders
- 53.31% loss rate
- 17,852.33 total profit

The analysis therefore highlights Southeast Asia as a region requiring additional investigation into pricing, discounting and product mix.

---

## 11. RFM Customer Segmentation

RFM analysis is performed at the customer level.

### R — Recency

Number of days since the customer's most recent purchase.

The reference date is defined as:

**maximum order date + 1 day**

### F — Frequency

Number of distinct orders placed by the customer.

### M — Monetary

Total sales generated by the customer.

Each dimension is scored from **1 to 5**.

- Recency: smaller is better
- Frequency: larger is better
- Monetary: larger is better

The three scores are combined into `RFM_total`.

### Customer segments

The analysis contains **795 customers**:

| Segment | Customers | Share |
|---|---:|---:|
| Developing Customers | 208 | 26.16% |
| General Customers | 180 | 22.64% |
| Churned Customers | 134 | 16.86% |
| New Customers | 115 | 14.47% |
| High-Value Customers | 93 | 11.70% |
| At-Risk High-Value Customers | 65 | 8.18% |

This segmentation is used in Power BI to compare customer sales, profitability and customer value.

---

## 12. Power BI Dashboard

The final Power BI dashboard contains **three pages**.

---

### Page 1 — Executive Overview

**Executive Overview | Sales, Profitability & Growth**

KPI cards:

- Total Sales
- Total Profit
- Total Orders
- Total Quantity
- Profit Margin
- Average Discount

Main visuals:

- Annual Sales & Profit Trend
- Sales & Profit Analysis by Category
- Sales vs. Profit Margin by Region

Slicers:

- Year
- Region
- Category
- Segment

**Purpose:** provide a high-level view of business performance, growth, category structure and regional profitability.

---

### Page 2 — Product & Profitability Analysis

**Product Mix | Profitability | Discount Diagnosis**

KPI cards:

- Total Sales
- Total Profit
- Profit Margin
- Average Discount

Main visuals:

- Sales & Profit by Sub-Category
- Discount vs. Profit Margin
- Top 10 Products by Profit
- Bottom 10 Products by Profit

Slicers:

- Year
- Region
- Category

**Purpose:** identify profitable products, loss-making products, sub-category differences and discount-related profitability problems.

---

### Page 3 — Customer & RFM Analysis

**Customer Value | Segmentation | Profitability**

KPI cards:

- Total Customers
- Total Sales
- Average Customer Value
- Customer Profit Margin

Main visuals:

- Customer Segment Distribution
- Sales & Profit by Customer Segment
- At-Risk High-Value Customers
- Customer Sales vs. Profit

Slicers:

- Year
- RFM Segment
- Region

**Purpose:** understand customer value distribution and identify valuable, developing, churned and at-risk customer groups.

---

## 13. Technology Stack

| Technology | Usage |
|---|---|
| Python | Data exploration, cleaning and feature engineering |
| Pandas | Data manipulation and aggregation |
| NumPy | Numerical processing |
| MySQL | Data storage and SQL analysis |
| SQL | Business analysis and aggregation |
| SQLAlchemy | Python-MySQL connection |
| PyMySQL | MySQL driver |
| Power BI | Interactive dashboard and visualization |
| Excel | SQL analysis result consolidation |

---

## 14. Project Structure

```text
Superstore_Data_Analysis/
│
├── README.md
│
├── data/
│   ├── SuperStore_Orders.csv
│   └── SuperStore_Orders_Cleaned.csv
│
├── python/
│   ├── 01_data_exploration.py
│   ├── 02_data_cleaning.py
│   ├── export_results.py
│   ├── growth_analysis.py
│   ├── rfm_analysis.py
│   ├── save_results.py
│   └── step2_rfm_and_loss.py
│
├── sql/
│   ├── superstore_sales.sql
│   ├── superstore_year_growth_yoy.sql
│   ├── superstore_month_growth_mom_yoy.sql
│   ├── superstore_category_year_yoy.sql
│   ├── superstore_rfm_customers.sql
│   └── superstore_loss_analysis.sql
│
├── analysis_results.xlsx
├── year_growth_yoy.csv
├── month_growth_mom_yoy.csv
├── category_year_yoy.csv
├── rfm_result.csv
├── loss_analysis.csv
│
└── powerbi/
    └── Superstore_Dashboard.pbix
```

---

## 15. Reproduction Workflow

### Step 1 — Prepare the environment

Install the required Python packages:

```bash
pip install pandas numpy sqlalchemy pymysql openpyxl
```

### Step 2 — Clean the data

Run:

```bash
python python/02_data_cleaning.py
```

This creates:

```text
data/SuperStore_Orders_Cleaned.csv
```

### Step 3 — Load the cleaned data into MySQL

Run the database import script after configuring the local MySQL connection:

```bash
python python/export_results.py
```

The cleaned data is loaded into the `sales` table.

### Step 4 — Run SQL analysis

The SQL files in `sql/` contain the corresponding MySQL analysis tables and results.

### Step 5 — Run RFM analysis

```bash
python python/rfm_analysis.py
```

This creates:

```text
rfm_result.csv
```

### Step 6 — Run loss analysis

```bash
python python/step2_rfm_and_loss.py
```

This creates:

```text
loss_analysis.csv
```

### Step 7 — Run growth analysis

```bash
python python/growth_analysis.py
```

This creates:

```text
year_growth_yoy.csv
month_growth_mom_yoy.csv
category_year_yoy.csv
```

### Step 8 — Export the ten SQL analysis results

```bash
python python/save_results.py
```

This creates:

```text
analysis_results.xlsx
```

### Step 9 — Open Power BI

Open:

```text
powerbi/Superstore_Dashboard.pbix
```

Refresh the data and review the three dashboard pages.

---

## 16. Resume Project Description

### Global Superstore Sales & Profitability Analysis | Python, SQL, Power BI

- Cleaned and transformed **51,290 transaction records** using Python/Pandas, including sales type conversion, date processing, shipping-time calculation and profitability feature engineering.
- Built a MySQL-based analytical workflow and completed **10 business-oriented SQL analyses** covering sales growth, category profitability, product performance, discount impact, customer contribution, shipping performance and regional loss rates.
- Developed an **RFM customer segmentation model for 795 customers**, classifying customers into six value/behavior segments including High-Value and At-Risk High-Value Customers.
- Built a **3-page Power BI dashboard** covering executive performance, product profitability and customer/RFM analysis with KPI cards, trend charts, comparison charts and interactive slicers.
- Identified key profitability issues, including the strong negative relationship between high discount ranges and average profit margin, as well as regional and product-level loss drivers.

---

## 17. GitHub Publishing Notes

Before publishing this repository:

1. **Do not upload database passwords.**
2. Replace hard-coded MySQL credentials in Python scripts with environment variables.
3. Add `.venv/`, `.idea/`, local configuration files and credential files to `.gitignore`.
4. The current project archive contains a directory named ` powerbi` with a leading space. Rename it to `powerbi`.
5. The current project already contains SQL files, so keep the `sql/` directory in the GitHub repository.
6. Rename the current `README` file to `README.md`.
7. Consider adding screenshots of the three Power BI pages under an `images/` directory.
8. Check the dataset's redistribution terms before publishing the raw CSV publicly.

---

## 18. Project Outcome

This project demonstrates an end-to-end data-analysis workflow rather than a single visualization task:

**Data Cleaning → Database Construction → SQL Analysis → Customer Segmentation → Business Diagnosis → Power BI Visualization**

The final output combines technical data-processing skills with business-oriented analysis and dashboard communication.

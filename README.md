# Superstore Sales Analysis

> End-to-end data analytics portfolio project using Python, MySQL, SQL,
> RFM customer segmentation, and Power BI.

## 📌 Overview

This project analyzes the Superstore sales dataset from an end-to-end
business analytics perspective.

The workflow covers:

**Data Exploration → Data Cleaning → MySQL → SQL Business Analysis → RFM
Segmentation → Power BI Visualization**

The goal is not only to describe sales performance, but also to identify
profitability drivers, loss-making areas, customer value segments, and
potential business actions.

### Project Highlights

-   **51,290** sales records analyzed
-   **795** customers analyzed with RFM segmentation
-   **10** core SQL business questions
-   **3-page** Power BI dashboard
-   Python-based data cleaning and analysis
-   MySQL database integration
-   SQL-based sales, growth, profitability, and loss analysis
-   RFM customer segmentation

------------------------------------------------------------------------

# 📊 Power BI Dashboard

The dashboard contains three pages designed for different business
analysis needs.

## 1. Executive Overview

Provides a high-level view of overall business performance, including:

-   Sales
-   Profit
-   Profit Margin
-   Average Discount
-   Sales & Profit by Year
-   Sales by Category
-   Sales by Region

![Executive Overview](images/dashboard_overview.png)

## 2. Product & Profitability Analysis

Focuses on product-level performance and profitability:

-   Sales and Profit by Sub-category
-   Discount vs. Profit Margin
-   Top 10 Products by Profit
-   Bottom 10 Products by Profit
-   Product profitability comparison

![Product & Profitability
Analysis](images/dashboard_product_profitability.png)

## 3. Customer & RFM Analysis

Focuses on customer value and segmentation:

-   Total Customers
-   Customer Segments
-   Customer Distribution
-   High-Value Customers
-   At-Risk Customers
-   Churned Customers
-   Customer profitability analysis

![Customer & RFM Analysis](images/dashboard_rfm.png)

------------------------------------------------------------------------

# 🎯 Business Questions

The project addresses several practical business questions:

1.  How did sales and profit change over time?
2.  Which categories and sub-categories generate the most sales and
    profit?
3.  Which products contribute the most and least profit?
4.  How does discount level relate to profitability?
5.  Which regions and product combinations have high loss rates?
6.  Which customers are the most valuable?
7.  Which customers may be at risk of churn?
8.  How can customer segments support targeted marketing strategies?

------------------------------------------------------------------------

# 🔍 Key Business Insights

## 1. Sales and Profit Growth

Sales and profit both increased substantially from 2011 to 2014.

  Year       Sales    Profit
  ------ --------- ---------
  2011     \$2.26M   \$0.25M
  2012     \$2.68M   \$0.31M
  2013     \$3.41M   \$0.41M
  2014     \$4.30M   \$0.50M

The strongest year-over-year growth occurred in 2013:

-   Sales YoY growth: **27.20%**
-   Profit YoY growth: **32.89%**

This indicates that the business expanded sales while also increasing
absolute profit during the analyzed period.

------------------------------------------------------------------------

## 2. Category Profitability

Technology generated the strongest overall profitability among the three
major categories.

  Category              Sales    Profit   Profit Margin
  ----------------- --------- --------- ---------------
  Technology          \$4.74M   \$0.66M          13.99%
  Furniture           \$4.11M   \$0.29M           6.98%
  Office Supplies     \$3.79M   \$0.52M          13.72%

Furniture generated substantial sales but had a significantly lower
profit margin than Technology and Office Supplies.

### Business implication

Furniture is a potential profitability improvement area. Further
investigation should focus on:

-   Discount levels
-   Product-level profitability
-   Sub-category performance
-   Regional differences

------------------------------------------------------------------------

## 3. Discount and Profitability

The analysis shows a strong association between higher discount levels
and lower profitability in this dataset.

  Discount Range     Profit Margin
  ---------------- ---------------
  0%                        26.48%
  1%--20%                   15.21%
  21%--40%                 -20.01%
  40%+                     -86.97%

The sharp decline in profit margin at higher discount levels indicates a
potential profitability risk from aggressive discounting.

### Business implication

Discount strategies should be evaluated based on profitability rather
than sales volume alone.

Potential actions:

-   Set discount thresholds by product category
-   Monitor heavily discounted products
-   Evaluate promotion-level profitability
-   Avoid excessive discounting on already low-margin products

> Note: This result shows an association in the analyzed dataset and
> should not be interpreted as proof that discounts alone cause losses.

------------------------------------------------------------------------

## 4. Regional Loss Analysis

The project analyzes loss rates across region, category, sub-category,
and discount ranges.

One particularly high-loss regional combination identified in the
analysis was Southeast Asia:

-   Orders: **3,129**
-   Loss-making orders: **1,668**
-   Loss rate: **53.31%**

### Business implication

High-loss regions should be investigated further using:

-   Product mix
-   Discount policy
-   Sub-category performance
-   Pricing
-   Shipping and operating costs

------------------------------------------------------------------------

# 👥 RFM Customer Segmentation

RFM analysis was used to evaluate customer value from three dimensions:

-   **Recency** --- how recently a customer purchased
-   **Frequency** --- how frequently a customer purchased
-   **Monetary** --- how much a customer spent

The analysis covers **795 customers** and divides them into six customer
segments.

Key segments include:

-   High-Value Customers
-   At-Risk High-Value Customers
-   Churned Customers
-   Developing Customers

### Potential Business Strategies

  Customer Segment               Potential Strategy
  ------------------------------ ---------------------------------
  High-Value Customers           Retention and loyalty programs
  At-Risk High-Value Customers   Targeted reactivation campaigns
  Developing Customers           Cross-selling and upselling
  Churned Customers              Win-back campaigns

RFM allows the business to move beyond overall customer averages and
prioritize customers based on their value and engagement.

------------------------------------------------------------------------

# 🛠️ Technical Workflow

``` text
Raw Superstore Dataset
        │
        ▼
Python Data Exploration
        │
        ▼
Python Data Cleaning
        │
        ▼
MySQL Database
        │
        ├──────────────► SQL Business Analysis
        │
        ├──────────────► RFM Customer Segmentation
        │
        └──────────────► Growth & Profitability Analysis
                                │
                                ▼
                         Analysis Results
                                │
                                ▼
                         Power BI Dashboard
```

------------------------------------------------------------------------

# 💻 Technologies

  Technology     Purpose
  -------------- ----------------------------------------------------------
  Python         Data exploration, cleaning, transformation, and analysis
  Pandas         Data manipulation and RFM analysis
  MySQL          Database storage and analytical queries
  SQL            Business analysis and aggregation
  Power BI       Interactive dashboard and visualization
  Git / GitHub   Version control and project documentation

------------------------------------------------------------------------

# 📁 Project Structure

``` text
Superstore_Data_Analysis/
│
├── data/
│   ├── SuperStore_Orders.csv
│   └── SuperStore_Orders_Cleaned.csv
│
├── python/
│   ├── 01_data_exploration.py
│   ├── 02_data_cleaning.py
│   ├── db_config.py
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
├── results/
│   ├── analysis_results.xlsx
│   ├── category_year_yoy.csv
│   ├── loss_analysis.csv
│   ├── month_growth_mom_yoy.csv
│   ├── rfm_result.csv
│   └── year_growth_yoy.csv
│
├── powerbi/
│   └── Superstore_Dashboard.pbix
│
├── images/
│   ├── dashboard_overview.png
│   ├── dashboard_product_profitability.png
│   └── dashboard_rfm.png
│
├── .env.example
├── .gitignore
└── README.md
```

------------------------------------------------------------------------

# 🚀 How to Run

## 1. Clone the repository

``` bash
git clone https://github.com/xxk1234/superstore-data-analysis.git
cd superstore-data-analysis
```

## 2. Create a virtual environment

``` bash
python -m venv .venv
```

On Windows PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

## 3. Install dependencies

``` bash
pip install pandas sqlalchemy pymysql openpyxl
```

## 4. Configure the database

Create a local `.env` file based on:

``` text
.env.example
```

The `.env` file is intentionally excluded from GitHub so database
credentials are not exposed.

## 5. Run the analysis scripts

The main analysis workflow is:

``` text
01_data_exploration.py
        ↓
02_data_cleaning.py
        ↓
save_results.py
        ↓
growth_analysis.py
        ↓
rfm_analysis.py
        ↓
step2_rfm_and_loss.py
        ↓
export_results.py
```

The generated results are stored in the `results/` directory.

------------------------------------------------------------------------

# 📈 Analysis Outputs

The project generates reusable analytical outputs:

  File                         Description
  ---------------------------- ---------------------------------------
  `analysis_results.xlsx`      Consolidated SQL analysis results
  `year_growth_yoy.csv`        Annual sales and profit YoY analysis
  `month_growth_mom_yoy.csv`   Monthly MoM and YoY analysis
  `category_year_yoy.csv`      Category-level annual growth analysis
  `rfm_result.csv`             Customer-level RFM results
  `loss_analysis.csv`          Loss-rate and profitability analysis

------------------------------------------------------------------------

# 📊 Main Analytical Areas

### Sales Growth

-   Year-over-year sales growth
-   Year-over-year profit growth
-   Month-over-month changes
-   Monthly sales trends
-   Category-level annual performance

### Profitability

-   Category profitability
-   Sub-category profitability
-   Product-level profit
-   Discount levels
-   Profit margins
-   Regional loss rates

### Customer Analytics

-   RFM scoring
-   Customer segmentation
-   High-value customer identification
-   At-risk customer identification
-   Churned customer identification

------------------------------------------------------------------------

# 💡 Business Recommendations

Based on the analysis, several areas can be considered for further
optimization:

### 1. Control excessive discounting

Higher discount levels are associated with substantially lower profit
margins in the analyzed data.

### 2. Improve Furniture profitability

Furniture has significant sales volume but a relatively low profit
margin compared with the other major categories.

### 3. Investigate regional loss drivers

High-loss regions should be further analyzed by product mix, discount,
pricing, and operating costs.

### 4. Use customer segmentation for targeted marketing

RFM segmentation can support retention, reactivation, cross-selling, and
win-back strategies.

------------------------------------------------------------------------

# ⚠️ Limitations

This project is based on the available Superstore dataset and is
intended as a portfolio data analytics project.

The analysis identifies patterns and associations but does not establish
causal relationships.

For example, the relationship between discount and profitability should
not automatically be interpreted as proof that discounts directly cause
losses. Further analysis would be required to control for product,
region, order characteristics, and other factors.

------------------------------------------------------------------------

# 🔮 Future Improvements

Potential extensions include:

-   Statistical testing of discount-profit relationships
-   Customer Lifetime Value (CLV) analysis
-   Cohort analysis
-   Automated ETL pipelines
-   Direct Power BI database connection
-   Scheduled data refresh
-   Customer churn prediction
-   Sales forecasting

------------------------------------------------------------------------

# 👤 Project Purpose

This project was developed as a portfolio project to demonstrate an
end-to-end data analytics workflow:

**Data Cleaning → Database Management → SQL Analysis → Customer
Segmentation → Business Insights → Data Visualization**

The focus is on combining technical data analysis skills with
business-oriented problem solving and communicating analytical findings
through an interactive dashboard.

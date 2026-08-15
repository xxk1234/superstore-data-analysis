# GitHub Project Structure

## Recommended Repository Name

```text
Superstore-Data-Analysis
```

The current project is already close to a GitHub-ready structure. The main task is to standardize naming and separate source data, analysis code, SQL and dashboard files clearly.

---

## 1. Recommended Final Structure

```text
Superstore-Data-Analysis/
│
├── README.md
├── .gitignore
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
├── results/
│   ├── analysis_results.xlsx
│   ├── year_growth_yoy.csv
│   ├── month_growth_mom_yoy.csv
│   ├── category_year_yoy.csv
│   ├── rfm_result.csv
│   └── loss_analysis.csv
│
├── powerbi/
│   └── Superstore_Dashboard.pbix
│
└── images/
    ├── page1_executive_overview.png
    ├── page2_product_profitability.png
    └── page3_customer_rfm.png
```

---

## 2. Mapping to the Current Project

The latest uploaded project currently contains:

```text
Superstore_Data_Analysis/
├── data/
├── python/
├── sql/
├── powerbi/
├── analysis_results.xlsx
├── year_growth_yoy.csv
├── month_growth_mom_yoy.csv
├── category_year_yoy.csv
├── rfm_result.csv
├── loss_analysis.csv
└── README
```

### Current `data/`

```text
data/
├── SuperStore_Orders.csv
└── SuperStore_Orders_Cleaned.csv
```

- `SuperStore_Orders.csv` — original transaction dataset
- `SuperStore_Orders_Cleaned.csv` — Python-cleaned dataset with 26 fields

---

## 3. Current Python Files

The latest project contains:

```text
python/
├── 01_data_exploration.py
├── 02_data_cleaning.py
├── export_results.py
├── growth_analysis.py
├── rfm_analysis.py
├── save_results.py
└── step2_rfm_and_loss.py
```

### Recommended naming

For a cleaner GitHub presentation, rename:

```text
export_results.py
→ 03_export_to_mysql.py

growth_analysis.py
→ 04_growth_analysis.py

rfm_analysis.py
→ 05_rfm_analysis.py

step2_rfm_and_loss.py
→ 06_loss_analysis.py

save_results.py
→ 07_export_sql_results.py
```

This makes the execution order easier to understand.

---

## 4. Current SQL Files

The latest project already contains a dedicated `sql/` directory:

```text
sql/
├── superstore_sales.sql
├── superstore_year_growth_yoy.sql
├── superstore_month_growth_mom_yoy.sql
├── superstore_category_year_yoy.sql
├── superstore_rfm_customers.sql
└── superstore_loss_analysis.sql
```

These should remain in the repository.

The SQL layer covers:

- Main Superstore sales table
- Annual YoY growth
- Monthly MoM / YoY growth
- Category-level YoY
- RFM customer data
- Loss analysis

---

## 5. Current Result Files

The latest project contains the following analytical outputs:

```text
analysis_results.xlsx
year_growth_yoy.csv
month_growth_mom_yoy.csv
category_year_yoy.csv
rfm_result.csv
loss_analysis.csv
```

For a cleaner repository, move these into:

```text
results/
```

Recommended final structure:

```text
results/
├── analysis_results.xlsx
├── year_growth_yoy.csv
├── month_growth_mom_yoy.csv
├── category_year_yoy.csv
├── rfm_result.csv
└── loss_analysis.csv
```

---

## 6. Power BI

The current Power BI file is:

```text
powerbi/Superstore_Dashboard.pbix
```

This is already a good filename and should be kept.

The dashboard contains three pages:

### Page 1

```text
Executive Overview
Sales, Profitability & Growth
```

Main elements:

- Total Sales
- Total Profit
- Total Orders
- Total Quantity
- Profit Margin
- Average Discount
- Annual Sales & Profit Trend
- Sales & Profit Analysis by Category
- Sales vs. Profit Margin by Region
- Year / Region / Category / Segment slicers

### Page 2

```text
Product & Profitability Analysis
Product Mix | Profitability | Discount Diagnosis
```

Main elements:

- Total Sales
- Total Profit
- Profit Margin
- Average Discount
- Sales & Profit by Sub-Category
- Discount vs. Profit Margin
- Top 10 Products by Profit
- Bottom 10 Products by Profit
- Year / Region / Category slicers

### Page 3

```text
Customer & RFM Analysis
Customer Value | Segmentation | Profitability
```

Main elements:

- Total Customers
- Total Sales
- Average Customer Value
- Customer Profit Margin
- Customer Segment Distribution
- Sales & Profit by Customer Segment
- At-Risk High-Value Customers
- Customer Sales vs. Profit
- Year / RFM Segment / Region slicers

---

## 7. Recommended `images/` Directory

For GitHub, add screenshots of the final Power BI pages:

```text
images/
├── page1_executive_overview.png
├── page2_product_profitability.png
└── page3_customer_rfm.png
```

Then reference them from `README.md`:

```markdown
## Dashboard Preview

### Page 1 — Executive Overview

![Page 1](images/page1_executive_overview.png)

### Page 2 — Product & Profitability

![Page 2](images/page2_product_profitability.png)

### Page 3 — Customer & RFM

![Page 3](images/page3_customer_rfm.png)
```

This will make the repository much more attractive to recruiters.

---

## 8. `.gitignore`

Create a `.gitignore` in the repository root:

```gitignore
# Python
__pycache__/
*.py[cod]
.venv/
venv/
env/

# IDE
.idea/
.vscode/

# Local configuration
.env
*.local

# Credentials
config.ini
secrets.ini

# OS
.DS_Store
Thumbs.db
```

Do **not** commit database passwords.

---

## 9. Database Credentials

The current Python scripts contain hard-coded MySQL connection information.

Before publishing to GitHub, replace it with environment variables.

Example:

```python
import os
from sqlalchemy import create_engine

user = os.getenv("MYSQL_USER")
password = os.getenv("MYSQL_PASSWORD")
host = os.getenv("MYSQL_HOST", "localhost")
database = os.getenv("MYSQL_DATABASE", "superstore")

engine = create_engine(
    f"mysql+pymysql://{user}:{password}@{host}/{database}"
)
```

Then store local credentials in `.env`:

```text
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_HOST=localhost
MYSQL_DATABASE=superstore
```

Add `.env` to `.gitignore`.

---

## 10. Important Current-Archive Cleanup

The latest uploaded ZIP contains:

```text
Superstore_Data_Analysis/ powerbi/
```

There is a **leading space before `powerbi`** in the directory name.

Rename it to:

```text
Superstore_Data_Analysis/powerbi/
```

The project also currently contains:

```text
README
```

Rename it to:

```text
README.md
```

The `output/` directory is currently empty and can be removed unless you plan to store additional generated files there.

---

## 11. Recommended Final GitHub Commit Sequence

### Commit 1 — Data cleaning

```text
Add raw and cleaned Superstore datasets
```

### Commit 2 — Python analysis

```text
Add data cleaning, growth and RFM analysis scripts
```

### Commit 3 — SQL analysis

```text
Add MySQL business analysis queries
```

### Commit 4 — Results

```text
Add analytical result files
```

### Commit 5 — Power BI

```text
Add three-page Power BI dashboard
```

### Commit 6 — Documentation

```text
Add project README and dashboard screenshots
```

---

## 12. Final Repository Presentation

The ideal GitHub landing page should communicate the project in this order:

```text
Project Title
        ↓
Short Project Description
        ↓
Technology Stack
        ↓
Business Objectives
        ↓
Key Findings
        ↓
Power BI Dashboard Screenshots
        ↓
Python / SQL / RFM Methodology
        ↓
Project Structure
        ↓
Reproduction Steps
        ↓
Resume-Relevant Skills
```

This structure makes it immediately clear to a data-analyst recruiter that the project covers:

**Python + SQL + MySQL + RFM + Power BI + Business Analysis**

rather than being only a Power BI visualization project.

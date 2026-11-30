# Superstore Sales Analysis

An end-to-end Data Analytics project using **Python, MySQL, and Microsoft Excel** to analyze retail sales data, identify business trends, evaluate profitability, and build an interactive dashboard.

## Project Overview

This project analyzes the Sample Superstore dataset to understand sales performance, profitability, customer behavior, product performance, regional trends, shipping performance, and the impact of discounts.

The project follows a complete analytics workflow, from data cleaning and exploratory analysis to SQL-based business analysis and interactive Excel dashboard development.

## Tools & Technologies

- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **Database:** MySQL
- **SQL:** Business analysis queries and aggregations
- **Microsoft Excel:** PivotTables, PivotCharts, slicers, KPI cards, interactive dashboard
- **Git & GitHub:** Version control and project hosting

## Dataset

- Original dataset: 10,194 records and 21 columns
- Reporting dataset: 9,695 records
- 499 future-dated records excluded using the fixed reporting cutoff of November 28, 2026
- Key fields include Order Date, Ship Date, Sales, Profit, Quantity, Discount, Category, Region, Customer, and Product details.

## Project Workflow

### 1. Python – Data Cleaning & Exploratory Data Analysis

- Loaded and inspected the original dataset.
- Checked missing values, duplicate records, and data quality.
- Validated shipping dates and order-level consistency.
- Identified and excluded future-dated records from the reporting dataset.
- Calculated business KPIs.
- Performed category, sub-category, regional, product, customer, shipping, time, and discount analysis.
- Generated charts and exported analysis results to CSV files.
- Developed business insights from the analysis.

### 2. MySQL – Business Analysis

- Created and connected to the MySQL database.
- Imported the cleaned reporting dataset.
- Used SQL queries to analyze business performance.
- Verified database results against Python analysis.

### 3. Microsoft Excel – Interactive Dashboard

Created an interactive dashboard using PivotTables, PivotCharts, and slicers.

**Dashboard KPIs:**
- Total Sales
- Total Profit
- Total Orders
- Profit Margin

**Dashboard visualizations:**
- Sales by Category
- Profit by Region
- Sales by Segment
- Monthly Sales Trend
- Top 10 Products by Sales
- Profit by Sub-Category

**Interactive filters:**
- Region
- Category
- Segment
- Year

## Key Business Results

| KPI | Result |
|---|---:|
| Total Sales | $2,234,222.15 |
| Total Profit | $283,523.64 |
| Total Orders | 4,863 |
| Total Quantity | 36,767 |
| Average Order Value | $459.43 |
| Profit Margin | 12.69% |

### Key Insights

- Technology generated the highest sales and profit among the three categories.
- The West region recorded the highest sales and profit.
- Furniture had the lowest category profit despite substantial sales.
- Consumer was the highest-performing customer segment by sales.
- The Canon imageCLASS 2200 Advanced Copier was the top product by sales and profit.
- Orders with no discount generated the highest total profit.
- Higher discount levels included several loss-making groups.

## Project Structure

```text
Sales-Data-Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── excel/
│   └── superstore_reporting.xlsx
│
├── reports/
│   └── charts/
│
├── sql/
│   └── analysis_queries.sql
│
├── src/
│   ├── __init__.py
│   └── analysis.py
│
├── import_to_mysql.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Python Analysis

### 1. Clone the repository

```bash
git clone https://github.com/Nachiket2014/Sales-Data-Analysis.git
cd Sales-Data-Analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the analysis

```bash
python main.py
```

Generated charts and CSV analysis results are saved in the `reports/charts/` and `data/processed/` directories.

## MySQL Configuration

To use the MySQL import script:

1. Create the `superstore_analysis` database.
2. Configure the MySQL connection in `import_to_mysql.py`.
3. Set the `MYSQL_PASSWORD` environment variable.
4. Run the import script when the target table is empty.

```powershell
$env:MYSQL_PASSWORD="your_mysql_password"
python import_to_mysql.py
```

**Note:** The import script includes duplicate protection and will stop if the target `orders` table already contains records. Do not run it again on an already populated table.

## Project Outcome

This project demonstrates an end-to-end data analytics workflow involving data preparation, exploratory analysis, SQL querying, business insights, and interactive dashboard development.

It helped strengthen practical skills in Python, SQL, Excel, data analysis, data visualization, and Git version control.

---

**Author:** Nachiket Avhad

**GitHub:** [Nachiket2014](https://github.com/Nachiket2014)

**Project Repository:** [Sales-Data-Analysis](https://github.com/Nachiket2014/Sales-Data-Analysis)

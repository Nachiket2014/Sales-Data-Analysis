# Superstore Sales Analysis

An end-to-end **Data Analytics project** using Python, MySQL, and Microsoft Excel to analyze Superstore sales data, identify business trends, and generate actionable insights.

## Project Overview

This project analyzes Superstore sales data to understand sales performance, profitability, customer behavior, product performance, regional trends, and the impact of discounts.

The project follows a complete data analytics workflow, from data cleaning and exploratory data analysis to SQL-based business analysis and an interactive Excel dashboard.

## Tools & Technologies

- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **Database:** MySQL
- **Query Language:** SQL
- **Visualization:** Microsoft Excel, PivotTables, PivotCharts, Slicers
- **Version Control:** Git and GitHub

## Dataset

The project uses the Superstore dataset containing order, customer, product, shipping, sales, and profit information.

| Description | Records |
|---|---:|
| Original dataset | 10,194 rows |
| Number of columns | 21 |
| Reporting dataset | 9,695 rows |
| Future-dated records excluded | 499 rows |

A fixed reporting cutoff date of **November 28, 2026** was applied to maintain consistency and reproducibility.

## Project Workflow

### 1. Python – Data Cleaning & Exploratory Data Analysis

- Loaded and explored the original dataset.
- Checked missing values, duplicate records, and data quality.
- Validated date fields and shipping information.
- Prepared the reporting dataset.
- Performed exploratory data analysis (EDA).
- Analyzed sales, profit, customers, products, categories, regions, discounts, and shipping.
- Generated visualizations and exported processed analysis files.

### 2. MySQL – Business Analysis

- Imported the cleaned reporting dataset into MySQL.
- Created SQL queries to analyze business performance.
- Analyzed sales and profit across categories, regions, segments, and products.
- Examined customer performance, shipping methods, and discount impact.
- Verified database results against Python analysis.

### 3. Microsoft Excel – Interactive Dashboard

Created an interactive sales dashboard using PivotTables, PivotCharts, KPI cards, and slicers.

**Dashboard KPIs**

- Total Sales
- Total Profit
- Total Orders
- Profit Margin

**Dashboard Visualizations**

- Sales by Category
- Profit by Region
- Sales by Segment
- Monthly Sales Trend
- Top 10 Products by Sales
- Profit by Sub-Category

**Interactive Filters**

- Region
- Category
- Segment
- Year

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Sales | $2,234,222.15 |
| Total Profit | $283,523.64 |
| Total Orders | 4,863 |
| Total Quantity Sold | 36,767 |
| Average Order Value | $459.43 |
| Profit Margin | 12.69% |

## Key Business Insights

1. **Category Performance:** Technology generated the highest sales and profit among the three product categories.
2. **Regional Performance:** The West region recorded the highest sales and profit.
3. **Profitability Challenge:** Furniture generated the lowest profit despite substantial sales.
4. **Customer Segment:** The Consumer segment contributed the highest sales.
5. **Product Performance:** Canon imageCLASS 2200 Advanced Copier was the top product by sales and profit.
6. **Discount Impact:** Orders without discounts generated the highest total profit. Higher discount levels included loss-making groups.

## Project Structure

```text
Sales-Data-Analysis/
│
├── data/
│   ├── raw/
│   │   └── sample_-_superstore.xls
│   │
│   └── processed/
│       ├── category_analysis.csv
│       ├── city_analysis.csv
│       ├── customer_analysis.csv
│       ├── discount_analysis.csv
│       ├── monthly_analysis.csv
│       ├── product_analysis.csv
│       ├── quarterly_analysis.csv
│       ├── regional_analysis.csv
│       ├── segment_analysis.csv
│       ├── shipping_analysis.csv
│       ├── state_analysis.csv
│       ├── subcategory_analysis.csv
│       ├── superstore_reporting.csv
│       └── yearly_analysis.csv
│
├── excel/
│   └── superstore_reporting.xlsx
│
├── reports/
│   └── charts/
│       ├── category_profit.png
│       ├── category_sales.png
│       ├── discount_profit.png
│       ├── monthly_sales.png
│       ├── regional_sales.png
│       ├── shipping_sales.png
│       └── top_products.png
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

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Nachiket2014/Sales-Data-Analysis.git
cd Sales-Data-Analysis
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Python Analysis

```bash
python main.py
```

This runs the analysis pipeline and generates processed datasets and visualizations.

## MySQL Setup

1. Install and start MySQL Server.
2. Create the database and user required by the project.
3. Check the database connection settings in `import_to_mysql.py`.
4. Set your MySQL password as an environment variable in Windows PowerShell:

```powershell
$env:MYSQL_PASSWORD="your_mysql_password"
```

5. Run the import script:

```bash
python import_to_mysql.py
```

6. Execute the SQL queries from `sql/analysis_queries.sql` in MySQL Workbench.

**Note:** Use your own database credentials. Do not commit passwords or other sensitive credentials to GitHub.

## Project Outcome

This project demonstrates an end-to-end data analytics workflow involving:

- Data cleaning and preparation using Python.
- Exploratory data analysis and visualization.
- SQL-based business analysis using MySQL.
- Interactive dashboard development in Microsoft Excel.
- Cross-tool validation of analytical results.
- Project version control using Git and GitHub.

## Author

**Nachiket Tanaji Avhad**

Computer Engineering Student | Aspiring Data Analyst

- **GitHub:** [Nachiket2014](https://github.com/Nachiket2014)
- **Project Repository:** [Superstore Sales Analysis](https://github.com/Nachiket2014/Sales-Data-Analysis)

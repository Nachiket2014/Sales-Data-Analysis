
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# =========================================================
# PROJECT DIRECTORIES
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "raw" / "sample_-_superstore.xls"
PROCESSED_PATH = BASE_DIR / "data" / "processed"
CHART_PATH = BASE_DIR / "reports" / "charts"


# =========================================================
# 1. LOAD DATA
# =========================================================

def load_data():
    """Load the original Superstore Orders dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_excel(DATA_PATH, sheet_name="Orders")

    # Convert date columns
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    return df


# =========================================================
# 2. DATA INSPECTION
# =========================================================

def inspect_data(df):
    """Inspect dataset structure and statistical information."""

    print("\n========== DATASET OVERVIEW ==========")

    print("Shape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nDataset Information:")
    df.info()

    print("\nStatistical Summary:")
    print(df.describe())


# =========================================================
# 3. DATA QUALITY
# =========================================================

def check_data_quality(df):
    """Check missing values, duplicates and date consistency."""

    print("\n========== DATA QUALITY ==========")

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nUnique Values:")
    print(df.nunique())

    # Check future-dated records
    today = pd.Timestamp.today().normalize()

    future_orders = df[df["Order Date"] > today]

    print("\nFuture-Dated Records:")
    print("Future-dated rows:", len(future_orders))
    print("Unique future-dated orders:", future_orders["Order ID"].nunique())

    if not future_orders.empty:
        print("\nSample Future-Dated Records:")
        print(
            future_orders[["Order ID", "Order Date"]]
            .drop_duplicates()
            .head(10)
        )

    # Check invalid shipping dates
    invalid_shipping = df[df["Ship Date"] < df["Order Date"]]

    print("\nInvalid Shipping Dates:")
    print("Rows where Ship Date is before Order Date:", len(invalid_shipping))
    print("Affected orders:", invalid_shipping["Order ID"].nunique())

    # Check order-level consistency
    order_checks = df.groupby("Order ID").agg(
        Ship_Mode_Count=("Ship Mode", "nunique"),
        Order_Date_Count=("Order Date", "nunique"),
        Ship_Date_Count=("Ship Date", "nunique")
    )

    inconsistent_orders = order_checks[
        (order_checks["Ship_Mode_Count"] > 1) |
        (order_checks["Order_Date_Count"] > 1) |
        (order_checks["Ship_Date_Count"] > 1)
    ]

    print("\nOrder-Level Consistency:")
    print("Orders with inconsistent shipping details:", len(inconsistent_orders))


# =========================================================
# 4. CREATE REPORTING DATASET
# =========================================================

def create_reporting_data(df):
    """
    Create a separate reporting dataset by excluding
    future-dated orders. The original dataset remains unchanged.
    """

    # Fixed reporting cutoff for reproducible project results
    cutoff_date = pd.Timestamp("2026-11-28")

    reporting_df = df[
        df["Order Date"] <= cutoff_date
    ].copy()

    excluded_rows = len(df) - len(reporting_df)
    excluded_orders = df.loc[
        df["Order Date"] > cutoff_date, "Order ID"
    ].nunique()

    print("\n========== REPORTING DATASET ==========")

    print("Original rows:", len(df))
    print("Reporting rows:", len(reporting_df))
    print("Excluded future-dated rows:", excluded_rows)
    print("Excluded future-dated orders:", excluded_orders)

    if reporting_df.empty:
        raise ValueError("Reporting dataset is empty.")

    return reporting_df


# =========================================================
# 5. BUSINESS KPIs
# =========================================================

def calculate_kpis(df):
    """Calculate overall business KPIs."""

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    total_quantity = df["Quantity"].sum()

    average_order_value = (
        total_sales / total_orders if total_orders else 0
    )

    profit_margin = (
        (total_profit / total_sales) * 100 if total_sales else 0
    )

    kpis = {
        "Total Sales": total_sales,
        "Total Profit": total_profit,
        "Total Orders": total_orders,
        "Total Quantity": total_quantity,
        "Average Order Value": average_order_value,
        "Profit Margin": profit_margin
    }

    print("\n========== BUSINESS KPIs ==========")

    for name, value in kpis.items():

        if name == "Profit Margin":
            print(f"{name}: {value:.2f}%")

        elif name in ["Total Orders", "Total Quantity"]:
            print(f"{name}: {value:,.0f}")

        else:
            print(f"{name}: ${value:,.2f}")

    return kpis


# =========================================================
# 6. CATEGORY ANALYSIS
# =========================================================

def category_analysis(df):
    """Analyze category and sub-category performance."""

    print("\n========== CATEGORY ANALYSIS ==========")

    category_data = df.groupby("Category").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum")
    )

    category_data["Profit_Margin"] = (
        category_data["Total_Profit"]
        .div(category_data["Total_Sales"].replace(0, pd.NA))
        .mul(100)
    )

    print("\nCategory Performance:")
    print(
        category_data.round(2)
        .sort_values("Total_Sales", ascending=False)
    )

    subcategory_data = df.groupby(
        ["Category", "Sub-Category"]
    ).agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum")
    )

    print("\nSub-Category Performance:")
    print(
        subcategory_data.round(2)
        .sort_values("Total_Sales", ascending=False)
    )

    print("\nCategory Insights:")
    print("Highest Sales:", category_data["Total_Sales"].idxmax())
    print("Lowest Sales:", category_data["Total_Sales"].idxmin())
    print("Highest Profit:", category_data["Total_Profit"].idxmax())
    print("Lowest Profit:", category_data["Total_Profit"].idxmin())

    return category_data, subcategory_data


# =========================================================
# 7. REGIONAL ANALYSIS
# =========================================================

def regional_analysis(df):
    """Analyze region, state and city performance."""

    print("\n========== REGIONAL ANALYSIS ==========")

    region_data = df.groupby("Region").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique"),
        Total_Quantity=("Quantity", "sum")
    )

    region_data["Profit_Margin"] = (
        region_data["Total_Profit"]
        .div(region_data["Total_Sales"].replace(0, pd.NA))
        .mul(100)
    )

    print("\nRegion Performance:")
    print(
        region_data.round(2)
        .sort_values("Total_Sales", ascending=False)
    )

    # Include country to avoid combining identical state names
    state_data = df.groupby(
        ["Country/Region", "State/Province"]
    ).agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique")
    )

    print("\nTop 10 States by Sales:")
    print(
        state_data.sort_values(
            "Total_Sales", ascending=False
        ).head(10).round(2)
    )

    # Include country and state to distinguish identical city names
    city_data = df.groupby(
        ["Country/Region", "State/Province", "City"]
    ).agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique")
    )

    print("\nTop 10 Cities by Sales:")
    print(
        city_data.sort_values(
            "Total_Sales", ascending=False
        ).head(10).round(2)
    )

    print("\nRegional Insights:")
    print("Highest Sales Region:", region_data["Total_Sales"].idxmax())
    print("Lowest Sales Region:", region_data["Total_Sales"].idxmin())
    print("Highest Profit Region:", region_data["Total_Profit"].idxmax())
    print("Lowest Profit Region:", region_data["Total_Profit"].idxmin())
    print("Top State:", state_data["Total_Sales"].idxmax())
    print("Top City:", city_data["Total_Sales"].idxmax())

    return region_data, state_data, city_data


# =========================================================
# 8. PRODUCT ANALYSIS
# =========================================================

def product_analysis(df):
    """Analyze product performance."""

    print("\n========== PRODUCT ANALYSIS ==========")

    product_data = df.groupby(
        ["Product ID", "Product Name"]
    ).agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum")
    )

    print("\nTop 10 Products by Sales:")
    print(
        product_data.sort_values(
            "Total_Sales", ascending=False
        ).head(10).round(2)
    )

    print("\nTop 10 Products by Profit:")
    print(
        product_data.sort_values(
            "Total_Profit", ascending=False
        ).head(10).round(2)
    )

    print("\nTop 10 Loss-Making Products:")
    print(
        product_data[product_data["Total_Profit"] < 0]
        .sort_values("Total_Profit")
        .head(10)
        .round(2)
    )

    print("\nProduct Insights:")
    print("Best Selling Product:", product_data["Total_Sales"].idxmax())
    print("Most Profitable Product:", product_data["Total_Profit"].idxmax())

    return product_data


# =========================================================
# 9. CUSTOMER ANALYSIS
# =========================================================

def customer_analysis(df):
    """Analyze customer and segment performance."""

    print("\n========== CUSTOMER ANALYSIS ==========")

    customer_data = df.groupby(
        ["Customer ID", "Customer Name"]
    ).agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique")
    )

    print("\nTop 10 Customers by Sales:")
    print(
        customer_data.sort_values(
            "Total_Sales", ascending=False
        ).head(10).round(2)
    )

    segment_data = df.groupby("Segment").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique"),
        Total_Quantity=("Quantity", "sum")
    )

    print("\nCustomer Segment Performance:")
    print(
        segment_data.round(2)
        .sort_values("Total_Sales", ascending=False)
    )

    print("\nCustomer Insights:")
    print("Highest Sales Customer:", customer_data["Total_Sales"].idxmax())
    print("Highest Sales Segment:", segment_data["Total_Sales"].idxmax())

    return customer_data, segment_data


# =========================================================
# 10. SHIPPING ANALYSIS
# =========================================================

def shipping_analysis(df):
    """Analyze shipping performance at unique order level."""

    print("\n========== SHIPPING ANALYSIS ==========")

    order_checks = df.groupby("Order ID").agg(
        Ship_Mode_Count=("Ship Mode", "nunique"),
        Order_Date_Count=("Order Date", "nunique"),
        Ship_Date_Count=("Ship Date", "nunique")
    )

    inconsistent_orders = order_checks[
        (order_checks["Ship_Mode_Count"] > 1) |
        (order_checks["Order_Date_Count"] > 1) |
        (order_checks["Ship_Date_Count"] > 1)
    ]

    if not inconsistent_orders.empty:
        raise ValueError(
            f"Found {len(inconsistent_orders)} orders with inconsistent "
            "shipping details."
        )

    order_shipping = df.groupby(
        "Order ID", as_index=False
    ).agg(
        Ship_Mode=("Ship Mode", "first"),
        Order_Date=("Order Date", "first"),
        Ship_Date=("Ship Date", "first"),
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )

    order_shipping["Delivery_Days"] = (
        order_shipping["Ship_Date"] -
        order_shipping["Order_Date"]
    ).dt.days

    if (order_shipping["Delivery_Days"] < 0).any():
        raise ValueError("Negative delivery days found.")

    shipping_data = order_shipping.groupby("Ship_Mode").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique"),
        Average_Delivery_Days=("Delivery_Days", "mean")
    ).reset_index()

    shipping_data["Average_Delivery_Days"] = (
        shipping_data["Average_Delivery_Days"].round(2)
    )

    print(shipping_data.to_string(index=False))

    return shipping_data


# =========================================================
# 11. TIME ANALYSIS
# =========================================================

def time_analysis(df):
    """Analyze yearly, quarterly and monthly sales trends."""

    print("\n========== TIME ANALYSIS ==========")

    time_df = df.copy()

    time_df["Year"] = time_df["Order Date"].dt.year
    time_df["Quarter"] = (
        time_df["Order Date"].dt.to_period("Q").astype(str)
    )
    time_df["Month"] = (
        time_df["Order Date"].dt.to_period("M").astype(str)
    )

    yearly_data = time_df.groupby("Year").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique")
    )

    print("\nYearly Performance:")
    print(yearly_data.round(2))

    quarterly_data = time_df.groupby("Quarter").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )

    print("\nQuarterly Performance:")
    print(quarterly_data.round(2))

    monthly_data = time_df.groupby("Month").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )

    print("\nTop 10 Months by Sales:")
    print(
        monthly_data.sort_values(
            "Total_Sales", ascending=False
        ).head(10).round(2)
    )

    print("\nTime Insights:")
    print("Best Sales Year:", yearly_data["Total_Sales"].idxmax())
    print("Best Sales Month:", monthly_data["Total_Sales"].idxmax())

    return yearly_data, quarterly_data, monthly_data


# =========================================================
# 12. DISCOUNT ANALYSIS
# =========================================================

def discount_analysis(df):
    """Analyze discount levels and their relationship with profit."""

    print("\n========== DISCOUNT ANALYSIS ==========")

    discount_data = df.groupby("Discount").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Orders=("Order ID", "nunique"),
        Average_Profit=("Profit", "mean")
    )

    discount_data["Profit_Margin"] = (
        discount_data["Total_Profit"]
        .div(discount_data["Total_Sales"].replace(0, pd.NA))
        .mul(100)
    )

    print("\nDiscount Performance:")
    print(discount_data.round(2).sort_index())

    print(
        "\nNote: An order may contain multiple discount levels. "
        "Therefore, Total_Orders can overlap between discount groups."
    )

    print("\nDiscount Insights:")
    print(
        "Highest Profit Discount:",
        discount_data["Total_Profit"].idxmax()
    )
    print(
        "Lowest Profit Discount:",
        discount_data["Total_Profit"].idxmin()
    )

    return discount_data


# =========================================================
# 13. VISUALIZATIONS
# =========================================================

def visualize_data(
    category_data,
    region_data,
    product_data,
    monthly_data,
    shipping_data,
    discount_data
):
    """Create and save business analysis charts."""

    print("\n========== CREATING VISUALIZATIONS ==========")

    CHART_PATH.mkdir(parents=True, exist_ok=True)

    # 1. Category sales
    category_data["Total_Sales"].sort_values().plot(
        kind="bar",
        title="Sales by Category",
        figsize=(9, 5)
    )
    plt.ylabel("Sales ($)")
    plt.xlabel("Category")
    plt.tight_layout()
    plt.savefig(CHART_PATH / "category_sales.png")
    plt.close()

    # 2. Category profit
    category_data["Total_Profit"].sort_values().plot(
        kind="bar",
        title="Profit by Category",
        figsize=(9, 5)
    )
    plt.ylabel("Profit ($)")
    plt.xlabel("Category")
    plt.tight_layout()
    plt.savefig(CHART_PATH / "category_profit.png")
    plt.close()

    # 3. Regional sales
    region_data["Total_Sales"].sort_values().plot(
        kind="bar",
        title="Sales by Region",
        figsize=(9, 5)
    )
    plt.ylabel("Sales ($)")
    plt.xlabel("Region")
    plt.tight_layout()
    plt.savefig(CHART_PATH / "regional_sales.png")
    plt.close()

    # 4. Top 10 products
    product_data["Total_Sales"].nlargest(10).sort_values().plot(
        kind="barh",
        title="Top 10 Products by Sales",
        figsize=(11, 7)
    )
    plt.xlabel("Sales ($)")
    plt.tight_layout()
    plt.savefig(CHART_PATH / "top_products.png")
    plt.close()

    # 5. Monthly sales trend
    monthly_data["Total_Sales"].plot(
        kind="line",
        marker="o",
        title="Monthly Sales Trend",
        figsize=(12, 5)
    )
    plt.ylabel("Sales ($)")
    plt.xlabel("Month")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(CHART_PATH / "monthly_sales.png")
    plt.close()

    # 6. Shipping mode performance
    shipping_data.set_index("Ship_Mode")["Total_Sales"].sort_values().plot(
        kind="bar",
        title="Sales by Shipping Mode",
        figsize=(9, 5)
    )
    plt.ylabel("Sales ($)")
    plt.xlabel("Ship Mode")
    plt.tight_layout()
    plt.savefig(CHART_PATH / "shipping_sales.png")
    plt.close()

    # 7. Discount and profit relationship
    discount_data["Total_Profit"].sort_index().plot(
        kind="bar",
        title="Profit by Discount Level",
        figsize=(9, 5)
    )
    plt.ylabel("Profit ($)")
    plt.xlabel("Discount")
    plt.tight_layout()
    plt.savefig(CHART_PATH / "discount_profit.png")
    plt.close()

    print(f"Charts saved successfully in: {CHART_PATH}")


# =========================================================
# 14. EXPORT ANALYSIS RESULTS
# =========================================================

def save_analysis_results(
    category_data,
    subcategory_data,
    region_data,
    state_data,
    city_data,
    product_data,
    customer_data,
    segment_data,
    shipping_data,
    yearly_data,
    quarterly_data,
    monthly_data,
    discount_data
):
    """Export analysis tables to CSV files."""

    PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

    results = {
        "category_analysis": category_data,
        "subcategory_analysis": subcategory_data,
        "regional_analysis": region_data,
        "state_analysis": state_data,
        "city_analysis": city_data,
        "product_analysis": product_data,
        "customer_analysis": customer_data,
        "segment_analysis": segment_data,
        "shipping_analysis": shipping_data,
        "yearly_analysis": yearly_data,
        "quarterly_analysis": quarterly_data,
        "monthly_analysis": monthly_data,
        "discount_analysis": discount_data
    }

    for name, result in results.items():
        result.to_csv(PROCESSED_PATH / f"{name}.csv")

    print("\nAnalysis results exported successfully.")
    print(f"CSV files saved in: {PROCESSED_PATH}")


# =========================================================
# 15. FINAL BUSINESS INSIGHTS
# =========================================================

def generate_business_insights(
    category_data,
    region_data,
    product_data,
    segment_data,
    monthly_data,
    discount_data
):
    """Summarize important business findings."""

    print("\n========== FINAL BUSINESS INSIGHTS ==========")

    print(
        "Best Category:",
        category_data["Total_Sales"].idxmax()
    )

    print(
        "Most Profitable Category:",
        category_data["Total_Profit"].idxmax()
    )

    print(
        "Highest Sales Region:",
        region_data["Total_Sales"].idxmax()
    )

    print(
        "Highest Profit Region:",
        region_data["Total_Profit"].idxmax()
    )

    print(
        "Best Selling Product:",
        product_data["Total_Sales"].idxmax()
    )

    print(
        "Best Customer Segment:",
        segment_data["Total_Sales"].idxmax()
    )

    print(
        "Best Sales Month:",
        monthly_data["Total_Sales"].idxmax()
    )

    print(
        "Discount Level with Highest Profit:",
        discount_data["Total_Profit"].idxmax()
    )

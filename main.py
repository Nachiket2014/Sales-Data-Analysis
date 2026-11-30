
from pathlib import Path
import pandas as pd

from src.analysis import (
    load_data,
    inspect_data,
    check_data_quality,
    calculate_kpis,
    category_analysis,
    regional_analysis,
    product_analysis,
    customer_analysis,
    shipping_analysis,
    time_analysis,
    discount_analysis,
    visualize_data,
    save_analysis_results,
    generate_business_insights
)


# Project directory
BASE_DIR = Path(__file__).resolve().parent
PROCESSED_PATH = BASE_DIR / "data" / "processed"


def main():
    """Run the complete Sample Superstore analysis pipeline."""

    print("\n========== STARTING PROJECT ANALYSIS ==========")

    # 1. Load original dataset
    df = load_data()

    # 2. Inspect original dataset
    inspect_data(df)

    # 3. Check original data quality
    check_data_quality(df)

    # 4. Identify future-dated records
    today = pd.Timestamp.today().normalize()

    future_df = df[df["Order Date"] > today]

    print("\n========== FUTURE-DATED RECORD CHECK ==========")
    print("Future-dated rows:", len(future_df))
    print("Unique future-dated orders:",
          future_df["Order ID"].nunique())

    # 5. Check invalid shipping dates
    invalid_shipping = df[df["Ship Date"] < df["Order Date"]]

    print("\n========== SHIPPING DATE VALIDATION ==========")
    print("Invalid shipping date rows:", len(invalid_shipping))
    print("Affected orders:",
          invalid_shipping["Order ID"].nunique())

    # 6. Check order-level shipping consistency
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

    print("\n========== ORDER-LEVEL CONSISTENCY ==========")
    print("Inconsistent orders:", len(inconsistent_orders))

    if not invalid_shipping.empty:
        raise ValueError("Invalid shipping dates found.")

    if not inconsistent_orders.empty:
        raise ValueError("Inconsistent shipping details found.")

    # 7. Create reporting dataset
    # 7. Create reporting dataset
    cutoff_date = pd.Timestamp("2026-11-28")

    reporting_df = df[
        df["Order Date"] <= cutoff_date
    ].copy()

    print("\n========== REPORTING DATASET ==========")
    print("Original rows:", len(df))
    print("Reporting rows:", len(reporting_df))
    excluded_df = df[df["Order Date"] > cutoff_date]

    print("Excluded future-dated rows:", len(excluded_df))
    print("Excluded future-dated orders:",
        excluded_df["Order ID"].nunique())
    
    # 8. Export reporting dataset for MySQL
    PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

    reporting_df.to_csv(
        PROCESSED_PATH / "superstore_reporting.csv",
        index=False
    )

    print("\nReporting dataset exported successfully.")
    print("File: data/processed/superstore_reporting.csv")

    # 9. Calculate overall KPIs
    calculate_kpis(reporting_df)

    # 10. Category analysis
    category_data, subcategory_data = category_analysis(
        reporting_df
    )

    # 11. Regional analysis
    region_data, state_data, city_data = regional_analysis(
        reporting_df
    )

    # 12. Product analysis
    product_data = product_analysis(reporting_df)

    # 13. Customer analysis
    customer_data, segment_data = customer_analysis(
        reporting_df
    )

    # 14. Shipping analysis
    shipping_data = shipping_analysis(reporting_df)

    # 15. Time analysis
    yearly_data, quarterly_data, monthly_data = time_analysis(
        reporting_df
    )

    # 16. Discount analysis
    discount_data = discount_analysis(reporting_df)

    # 17. Create visualizations
    visualize_data(
        category_data,
        region_data,
        product_data,
        monthly_data,
        shipping_data,
        discount_data
    )

    # 18. Export analysis results
    save_analysis_results(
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
    )

    # 19. Generate final business insights
    generate_business_insights(
        category_data,
        region_data,
        product_data,
        segment_data,
        monthly_data,
        discount_data
    )

    print("\n========== PROJECT ANALYSIS COMPLETED ==========")


if __name__ == "__main__":
    main()

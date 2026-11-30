
import os
import pandas as pd
import mysql.connector

from pathlib import Path


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

CSV_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "superstore_reporting.csv"
)

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "sales_user",
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": "superstore_analysis"
}

TABLE_NAME = "orders"

COLUMNS = [
    "Row ID",
    "Order ID",
    "Order Date",
    "Ship Date",
    "Ship Mode",
    "Customer ID",
    "Customer Name",
    "Segment",
    "Country/Region",
    "City",
    "State/Province",
    "Postal Code",
    "Region",
    "Product ID",
    "Category",
    "Sub-Category",
    "Product Name",
    "Sales",
    "Quantity",
    "Discount",
    "Profit"
]


# ==========================================
# 2. DATE CONVERSION
# ==========================================

def convert_date_column(series):
    """Convert supported date formats into Python dates."""

    def parse_date(value):

        if pd.isna(value):
            return None

        value = str(value).strip()

        formats = [
            "%Y-%m-%d",
            "%d-%m-%Y"
        ]

        for date_format in formats:

            try:
                return pd.to_datetime(
                    value,
                    format=date_format,
                    errors="raise"
                ).date()

            except ValueError:
                continue

        raise ValueError(
            f"Unsupported date format: {value}"
        )

    return series.apply(parse_date)


# ==========================================
# 3. LOAD AND VALIDATE CSV
# ==========================================

def load_data():

    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"CSV file not found: {CSV_PATH}"
        )

    print("Reading CSV file...")

    df = pd.read_csv(
        CSV_PATH,
        dtype={"Postal Code": "string"}
    )

    if df.empty:
        raise ValueError("CSV file is empty.")

    missing_columns = [
        column
        for column in COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    df = df[COLUMNS].copy()

    print("CSV rows:", len(df))

    print("Converting date columns...")

    df["Order Date"] = convert_date_column(
        df["Order Date"]
    )

    df["Ship Date"] = convert_date_column(
        df["Ship Date"]
    )

    # Convert pandas NaN values to None
    df = df.astype(object).where(
        pd.notna(df),
        None
    )

    return df


# ==========================================
# 4. CONNECT TO MYSQL
# ==========================================

def create_connection():

    if not DB_CONFIG["password"]:
        raise ValueError(
            "MYSQL_PASSWORD environment variable "
            "is not set."
        )

    print("Connecting to MySQL...")

    return mysql.connector.connect(**DB_CONFIG)


# ==========================================
# 5. IMPORT DATA
# ==========================================

def import_data():

    connection = None
    cursor = None

    try:

        # Load CSV
        df = load_data()

        expected_rows = len(df)

        # Connect to database
        connection = create_connection()

        cursor = connection.cursor()

        # Check existing records
        cursor.execute(
            f"SELECT COUNT(*) FROM `{TABLE_NAME}`"
        )

        existing_rows = cursor.fetchone()[0]

        if existing_rows > 0:

            raise RuntimeError(
                f"Import stopped: '{TABLE_NAME}' "
                f"already contains {existing_rows} rows. "
                "Clear or verify the table before importing."
            )

        # Prepare SQL query
        column_names = ", ".join(
            f"`{column}`"
            for column in COLUMNS
        )

        placeholders = ", ".join(
            ["%s"] * len(COLUMNS)
        )

        query = (
            f"INSERT INTO `{TABLE_NAME}` "
            f"({column_names}) "
            f"VALUES ({placeholders})"
        )

        # Prepare records
        data = [
            tuple(row)
            for row in df.itertuples(
                index=False,
                name=None
            )
        ]

        print("Importing records into MySQL...")

        cursor.executemany(query, data)

        # Commit transaction
        connection.commit()

        # Verify imported rows
        cursor.execute(
            f"SELECT COUNT(*) FROM `{TABLE_NAME}`"
        )

        total_rows = cursor.fetchone()[0]

        print("\n========== IMPORT RESULT ==========")

        print("CSV rows:", expected_rows)
        print("Rows inserted:", cursor.rowcount)
        print("Total rows in MySQL:", total_rows)

        if total_rows == expected_rows:

            print("Verification: PASSED")

        else:

            print("Verification: FAILED")

    except Exception as error:

        if connection and connection.is_connected():
            connection.rollback()

        print("\n========== IMPORT FAILED ==========")
        print("Error:", error)

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

        print("\nMySQL connection closed.")


# ==========================================
# 6. EXECUTE SCRIPT
# ==========================================

if __name__ == "__main__":
    import_data()

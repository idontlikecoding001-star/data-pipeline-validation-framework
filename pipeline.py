import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "postgresql://neondb_owner:npg_OB65kThCGSmK@ep-old-tooth-aztf5ib7-pooler.c-3.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

engine = create_engine(DATABASE_URL)
print("Pipeline file executed")


def extract_data():
    df = pd.read_csv("Bike Prices.csv")
    return df


def transform_data():
    df = extract_data()

    df.columns = df.columns.str.strip()

    df["Bikes_Age"] = 2026 - df["Year"]

    df["Depreciation"] = (
        df["Ex_Showroom_Price"]
        - df["Selling_Price"]
    )

    return df


def load_data():
    df = transform_data()

    df.to_sql(
        "bike_prices",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data Loaded Successfully")


def row_count_check():
    source_df = transform_data()

    source_count = len(source_df)

    query = """
    SELECT COUNT(*) AS total_rows
    FROM bike_prices
    """

    target_count = pd.read_sql(
        query,
        engine
    )["total_rows"][0]

    return source_count == target_count


def null_check():

    data = pd.read_sql(
        "SELECT * FROM bike_prices",
        engine
    )

    return data.isnull().sum().sum() == 0


def duplicate_check():

    data = pd.read_sql(
        "SELECT * FROM bike_prices",
        engine
    )

    return data.duplicated().sum() == 0


def validate_data():

    results = {
        "Row Count": row_count_check(),
        "Null Check": null_check(),
        "Duplicate Check": duplicate_check()
    }

    print(results)

    return results


def run_pipeline():

    load_data()

    validate_data()

    print("Pipeline Completed Successfully")

if __name__ == "__main__":
    run_pipeline()  
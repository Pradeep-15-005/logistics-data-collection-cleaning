
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR.parent
    / "data"
    / "processed"
    / "cleaned_logistics_orders.csv"
)

OUTPUT_DIR = BASE_DIR / "data"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "validated_logistics_orders.csv"


def prepare_data():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    required_columns = [
        "order_id",
        "order_status",
        "order_purchase_timestamp",
        "delivery_days",
        "delivery_delay_days",
        "total_item_price",
        "total_freight_value"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    df = df.drop_duplicates(subset="order_id").copy()

    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"],
        errors="coerce"
    )

    numeric_columns = [
        "delivery_days",
        "delivery_delay_days",
        "total_item_price",
        "total_freight_value"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    df = df.dropna(
        subset=["order_id", "order_purchase_timestamp"]
    )

    df = df[
        (df["delivery_days"].isna())
        | (df["delivery_days"] >= 0)
    ]

    df.to_csv(OUTPUT_FILE, index=False)

    print("DATA PREPARATION COMPLETED")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:")
    print(df.isnull().sum())

    print("Saved:", OUTPUT_FILE)

    return df


if __name__ == "__main__":
    prepare_data()

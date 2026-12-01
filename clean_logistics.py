"""
Week 1 - Logistics Data Collection and Cleaning
Dataset: Brazilian E-Commerce Public Dataset by Olist (Kaggle)

Expected folder structure:
project/
  clean_logistics.py
  data/raw/
    olist_orders_dataset.csv
    olist_order_items_dataset.csv
    olist_customers_dataset.csv
    ... (other Olist CSV files are optional)

Install:
    python -m pip install pandas numpy

Run:
    python clean_logistics.py --input-dir data/raw --output-dir data/processed

The script does not invent or fill delivery outcomes. It preserves raw files,
logs cleaning actions, and writes a reproducible cleaned order-level dataset.
"""

from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd

DATE_COLUMNS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]

def load_csv(path: Path) -> pd.DataFrame:
    """Read a CSV safely; Olist files are normally UTF-8/ASCII compatible."""
    if not path.exists():
        raise FileNotFoundError(f"Required input file not found: {path}")
    return pd.read_csv(path, low_memory=False)

def clean_orders(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    df = raw.copy()
    initial_rows = len(df)
    df.columns = df.columns.str.strip().str.lower()
    audit = {"input_rows": initial_rows, "duplicate_order_ids_removed": 0,
             "invalid_purchase_dates_removed": 0, "negative_delivery_intervals_removed": 0}

    # Remove repeated records and keep one record per order_id.
    df = df.drop_duplicates()
    if "order_id" not in df.columns:
        raise ValueError("orders file must contain order_id")
    before = len(df)
    df = df.drop_duplicates(subset=["order_id"], keep="first")
    audit["duplicate_order_ids_removed"] = before - len(df)

    # Convert timestamps consistently; unparseable values become NaT.
    for col in DATE_COLUMNS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce", utc=True)

    # An order without a purchase timestamp cannot support time-based analysis.
    if "order_purchase_timestamp" in df.columns:
        before = len(df)
        df = df[df["order_purchase_timestamp"].notna()].copy()
        audit["invalid_purchase_dates_removed"] = before - len(df)

    # Calculate delivery duration and delay only where the required dates exist.
    if {"order_delivered_customer_date", "order_purchase_timestamp"}.issubset(df.columns):
        df["delivery_days"] = (
            df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
        ).dt.total_seconds() / 86400
        invalid = df["delivery_days"].lt(0)
        audit["negative_delivery_intervals_removed"] = int(invalid.sum())
        df.loc[invalid, "delivery_days"] = np.nan

    if {"order_delivered_customer_date", "order_estimated_delivery_date"}.issubset(df.columns):
        df["delivery_delay_days"] = (
            df["order_delivered_customer_date"] - df["order_estimated_delivery_date"]
        ).dt.total_seconds() / 86400
        # Positive = delivered after estimate; negative = earlier than estimate.
    audit["output_rows"] = len(df)
    audit["missing_values_by_column"] = {
        str(k): int(v) for k, v in df.isna().sum().items()
    }
    return df, audit

def clean_items(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    df = raw.copy()
    df.columns = df.columns.str.strip().str.lower()
    start = len(df)
    df = df.drop_duplicates()
    audit = {"input_rows": start, "exact_duplicates_removed": start - len(df)}
    for col in ("price", "freight_value"):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            # Negative prices/freight are invalid for this basic shipment-cost analysis.
            invalid = df[col].lt(0)
            audit[f"negative_{col}_set_missing"] = int(invalid.sum())
            df.loc[invalid, col] = np.nan
    audit["output_rows"] = len(df)
    audit["missing_values_by_column"] = {
        str(k): int(v) for k, v in df.isna().sum().items()
    }
    return df, audit

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", default="data/raw")
    parser.add_argument("--output-dir", default="data/processed")
    args = parser.parse_args()
    src, out = Path(args.input_dir), Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    orders_raw = load_csv(src / "olist_orders_dataset.csv")
    items_raw = load_csv(src / "olist_order_items_dataset.csv")
    orders, orders_audit = clean_orders(orders_raw)
    items, items_audit = clean_items(items_raw)

    # Item table has multiple rows per order; aggregate before joining to order-level data.
    item_summary = items.groupby("order_id", as_index=False).agg(
        item_count=("order_item_id", "count") if "order_item_id" in items.columns else ("order_id", "size"),
        total_item_price=("price", "sum"),
        total_freight_value=("freight_value", "sum"),
    )
    result = orders.merge(item_summary, on="order_id", how="left", validate="one_to_one")

    # Missing item summaries remain missing; do not silently replace them with zero.
    result.to_csv(out / "cleaned_logistics_orders.csv", index=False)
    items.to_csv(out / "cleaned_order_items.csv", index=False)

    metrics = {
        "dataset": "Brazilian E-Commerce Public Dataset by Olist",
        "orders": orders_audit,
        "order_items": items_audit,
        "cleaned_order_count": int(len(result)),
        "delivered_order_count": int(result["order_status"].eq("delivered").sum())
            if "order_status" in result.columns else None,
        "mean_delivery_days": float(result["delivery_days"].mean())
            if "delivery_days" in result.columns and result["delivery_days"].notna().any() else None,
        "late_delivery_count": int(result["delivery_delay_days"].gt(0).sum())
            if "delivery_delay_days" in result.columns else None,
    }
    with open(out / "cleaning_audit_and_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False, default=str)

    print("Cleaning completed.")
    print(f"Cleaned orders: {out / 'cleaned_logistics_orders.csv'}")
    print(f"Cleaned items:  {out / 'cleaned_order_items.csv'}")
    print(f"Audit/metrics:  {out / 'cleaning_audit_and_metrics.json'}")
    print(json.dumps(metrics, indent=2, ensure_ascii=False, default=str))

if __name__ == "__main__":
    main()

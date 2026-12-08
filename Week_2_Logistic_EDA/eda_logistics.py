"""
Week 2 - Logistics Exploratory Data Analysis (EDA)
Dataset: Brazilian E-Commerce Public Dataset by Olist
Run from the project root:
    py eda_logistics.py --input-dir data/processed --output-dir visualizations --report-dir results
"""

from pathlib import Path
import argparse
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Seaborn supplies a consistent statistical-plot style; charts are built with Matplotlib.
sns.set_theme(style="whitegrid")

DATE_COLUMNS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]

def main():
    parser = argparse.ArgumentParser(description="Explore cleaned Olist logistics data.")
    parser.add_argument("--input-dir", default="data/processed")
    parser.add_argument("--output-dir", default="visualizations")
    parser.add_argument("--report-dir", default="results")
    args = parser.parse_args()

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    report_dir = Path(args.report_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)

    orders_path = input_dir / "cleaned_logistics_orders.csv"
    items_path = input_dir / "cleaned_order_items.csv"
    if not orders_path.exists() or not items_path.exists():
        raise FileNotFoundError(
            "Both cleaned_logistics_orders.csv and cleaned_order_items.csv "
            f"must be present in {input_dir.resolve()}"
        )

    # Load the Week 1 cleaned datasets.
    orders = pd.read_csv(orders_path)
    items = pd.read_csv(items_path)

    # Convert date fields to timezone-aware datetime values.
    for column in DATE_COLUMNS:
        if column in orders.columns:
            orders[column] = pd.to_datetime(orders[column], errors="coerce", utc=True)

    required_order_columns = {
        "order_id", "order_status", "order_purchase_timestamp",
        "delivery_days", "delivery_delay_days", "total_freight_value",
        "total_item_price", "item_count"
    }
    missing = required_order_columns.difference(orders.columns)
    if missing:
        raise ValueError(f"Orders dataset is missing required columns: {sorted(missing)}")

    # Focus delivery-time analysis only on delivered orders with valid durations.
    delivered = orders.loc[orders["order_status"].eq("delivered")].copy()
    delivery = delivered.loc[
        delivered["delivery_days"].notna() & delivered["delivery_days"].ge(0)
    ].copy()

    # Basic dataset summaries.
    status_counts = orders["order_status"].value_counts(dropna=False)
    monthly = (
        orders.dropna(subset=["order_purchase_timestamp"])
        .assign(month=lambda df: df["order_purchase_timestamp"].dt.strftime("%Y-%m"))
        .groupby("month").size()
    )

    # 1. Order status distribution.
    fig, ax = plt.subplots(figsize=(10, 6))
    counts = status_counts.sort_values(ascending=False)
    bars = ax.bar(counts.index.astype(str), counts.values)
    ax.set(title="Order Status Distribution", xlabel="Order status", ylabel="Number of orders")
    ax.tick_params(axis="x", rotation=30)
    for bar in bars:
        ax.annotate(f"{int(bar.get_height()):,}",
                    (bar.get_x() + bar.get_width()/2, bar.get_height()),
                    ha="center", va="bottom", fontsize=8)
    fig.tight_layout()
    fig.savefig(output_dir / "01_order_status_distribution.png", dpi=180)
    plt.close(fig)

    # 2. Delivery duration histogram.
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(delivery["delivery_days"].dropna(), bins=50)
    mean_days = delivery["delivery_days"].mean()
    median_days = delivery["delivery_days"].median()
    ax.axvline(mean_days, linestyle=":", label=f"Mean: {mean_days:.2f} days")
    ax.axvline(median_days, linestyle="--", label=f"Median: {median_days:.2f} days")
    ax.set_xlim(left=0, right=100)
    ax.set(title="Distribution of Delivery Duration",
           xlabel="Delivery duration (days)", ylabel="Number of delivered orders")
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_dir / "02_delivery_duration_histogram.png", dpi=180)
    plt.close(fig)

    # 3. Box plot to inspect unusually long delivery durations.
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.boxplot(delivery["delivery_days"].dropna(), vert=False, showfliers=True)
    ax.set_xlim(left=0, right=100)
    ax.set(title="Delivery Duration: Outlier Inspection",
           xlabel="Delivery duration (days)")
    fig.tight_layout()
    fig.savefig(output_dir / "03_delivery_duration_boxplot.png", dpi=180)
    plt.close(fig)

    # 4. Monthly order volume trend.
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(pd.to_datetime(monthly.index), monthly.values, marker="o", linewidth=1.8)
    ax.set(title="Monthly Order Volume", xlabel="Purchase month", ylabel="Number of orders")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(output_dir / "04_monthly_order_trend.png", dpi=180)
    plt.close(fig)

    # 5. Freight value against delivery duration; use a reproducible sample for readability.
    scatter = delivery[["total_freight_value", "delivery_days"]].dropna()
    if len(scatter) > 5000:
        scatter = scatter.sample(5000, random_state=42)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(scatter["total_freight_value"], scatter["delivery_days"], alpha=0.3, s=15)
    if not scatter.empty:
        ax.set_xlim(left=0, right=scatter["total_freight_value"].quantile(0.99))
        ax.set_ylim(bottom=0, top=delivery["delivery_days"].quantile(0.99))
    ax.set(title="Freight Value vs Delivery Duration (sample)",
           xlabel="Total freight value per order", ylabel="Delivery duration (days)")
    fig.tight_layout()
    fig.savefig(output_dir / "05_freight_vs_delivery_scatter.png", dpi=180)
    plt.close(fig)

    # 6. Correlation heatmap of selected numeric order-level metrics.
    numeric_columns = [
        "delivery_days", "delivery_delay_days", "item_count",
        "total_item_price", "total_freight_value"
    ]
    correlation = delivered[numeric_columns].corr()
    fig, ax = plt.subplots(figsize=(9, 7))
    image = ax.imshow(correlation.values, vmin=-1, vmax=1, aspect="auto")
    ax.set_xticks(range(len(numeric_columns)), labels=numeric_columns, rotation=35, ha="right")
    ax.set_yticks(range(len(numeric_columns)), labels=numeric_columns)
    for row in range(len(numeric_columns)):
        for col in range(len(numeric_columns)):
            ax.text(col, row, f"{correlation.iloc[row, col]:.2f}",
                    ha="center", va="center")
    fig.colorbar(image, ax=ax, label="Pearson correlation")
    ax.set_title("Correlation Between Logistics and Order Metrics")
    fig.tight_layout()
    fig.savefig(output_dir / "06_correlation_heatmap.png", dpi=180)
    plt.close(fig)

    # 7. Freight value distribution.
    freight = delivered["total_freight_value"].dropna()
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(freight, bins=50)
    if not freight.empty:
        ax.set_xlim(left=0, right=freight.quantile(0.99))
    ax.set(title="Distribution of Total Freight Value per Order",
           xlabel="Freight value per order", ylabel="Number of delivered orders")
    fig.tight_layout()
    fig.savefig(output_dir / "07_freight_value_distribution.png", dpi=180)
    plt.close(fig)

    # Calculate actual metrics. Positive delay means actual delivery was after estimate.
    late_count = int(delivery["delivery_delay_days"].gt(0).sum())
    metrics = {
        "orders_rows": int(len(orders)),
        "orders_columns_in_source": int(orders.shape[1] - (1 if "purchase_month" in orders.columns else 0)),
        "order_items_rows": int(len(items)),
        "order_items_columns": int(items.shape[1]),
        "order_status_counts": {str(k): int(v) for k, v in status_counts.items()},
        "delivered_orders": int(len(delivered)),
        "valid_delivered_orders_for_duration_analysis": int(len(delivery)),
        "mean_delivery_days": round(float(delivery["delivery_days"].mean()), 3),
        "median_delivery_days": round(float(delivery["delivery_days"].median()), 3),
        "late_deliveries": late_count,
        "late_delivery_rate_percent": round(float(delivery["delivery_delay_days"].gt(0).mean() * 100), 3),
        "mean_total_freight_value_per_delivered_order": round(float(freight.mean()), 2),
        "median_total_freight_value_per_delivered_order": round(float(freight.median()), 2),
        "purchase_date_start": str(orders["order_purchase_timestamp"].min()),
        "purchase_date_end": str(orders["order_purchase_timestamp"].max()),
        "orders_missing_values": {k: int(v) for k, v in orders.isna().sum().items()},
        "order_items_missing_values": {k: int(v) for k, v in items.isna().sum().items()},
        "duplicate_order_ids": int(orders["order_id"].duplicated().sum()),
        "exact_duplicate_order_item_rows": int(items.duplicated().sum()),
        "correlations": correlation.round(4).to_dict(),
    }
    with open(report_dir / "week2_eda_metrics.json", "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4)

    print("EDA completed successfully.")
    print(f"Orders analyzed: {len(orders):,}")
    print(f"Order-item rows analyzed: {len(items):,}")
    print(f"Delivered orders: {len(delivered):,}")
    print(f"Mean delivery duration: {mean_days:.2f} days")
    print(f"Median delivery duration: {median_days:.2f} days")
    print(f"Late deliveries: {late_count:,}")
    print(f"Charts saved in: {output_dir.resolve()}")
    print(f"Metrics saved in: {(report_dir / 'week2_eda_metrics.json').resolve()}")

if __name__ == "__main__":
    main()
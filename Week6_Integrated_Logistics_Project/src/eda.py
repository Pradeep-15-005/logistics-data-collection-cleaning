
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data" / "validated_logistics_orders.csv"
OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def run_eda():

    df = pd.read_csv(INPUT_FILE)

    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"],
        errors="coerce"
    )

    # 1. Order status distribution
    plt.figure(figsize=(9, 5))
    df["order_status"].value_counts().plot(kind="bar")
    plt.title("Order Status Distribution")
    plt.xlabel("Order Status")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "01_order_status.png", dpi=300)
    plt.close()

    # 2. Monthly order trend
    monthly = (
        df.dropna(subset=["order_purchase_timestamp"])
        .set_index("order_purchase_timestamp")
        .resample("ME")["order_id"]
        .count()
    )

    plt.figure(figsize=(10, 5))
    monthly.plot()
    plt.title("Monthly Order Trend")
    plt.xlabel("Month")
    plt.ylabel("Orders")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "02_monthly_orders.png", dpi=300)
    plt.close()

    # 3. Delivery duration
    plt.figure(figsize=(9, 5))
    sns.histplot(
        df["delivery_days"].dropna(),
        bins=30,
        kde=True
    )
    plt.title("Delivery Duration Distribution")
    plt.xlabel("Delivery Days")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "03_delivery_duration.png", dpi=300)
    plt.close()

    # 4. Delivery delay
    plt.figure(figsize=(9, 5))
    sns.histplot(
        df["delivery_delay_days"].dropna(),
        bins=30,
        kde=True
    )
    plt.title("Delivery Delay Distribution")
    plt.xlabel("Delay Days")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "04_delivery_delay.png", dpi=300)
    plt.close()

    # 5. Freight value
    plt.figure(figsize=(9, 5))
    sns.histplot(
        df["total_freight_value"].dropna(),
        bins=30,
        kde=True
    )
    plt.title("Freight Value Distribution")
    plt.xlabel("Freight Value")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "05_freight_distribution.png", dpi=300)
    plt.close()

    print("\nEDA COMPLETED")
    print("\nOrder status:")
    print(df["order_status"].value_counts())

    print("\nDelivery statistics:")
    print(df["delivery_days"].describe())

    print("\nFreight statistics:")
    print(df["total_freight_value"].describe())


if __name__ == "__main__":
    run_eda()

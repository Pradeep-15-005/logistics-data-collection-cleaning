
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = BASE_DIR / "results"
VIS_DIR = BASE_DIR / "visualizations"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
VIS_DIR.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)

SCENARIOS = {
    "Normal Operations": (1.0, 0, 0.95, 1.0),
    "Heavy Traffic": (1.5, 0, 0.95, 1.0),
    "Bad Weather": (1.2, 30, 0.95, 1.0),
    "Limited Vehicles": (1.0, 0, 0.65, 1.0),
    "High Demand": (1.2, 0, 0.95, 1.5),
    "Combined Disruptions": (1.5, 30, 0.65, 1.5)
}


def run_simulation():

    original_orders = 1000
    runs = 100
    delivery_target = 180

    records = []

    for scenario, settings in SCENARIOS.items():

        traffic, weather, vehicle_prob, demand_factor = settings

        for run in range(1, runs + 1):

            order_count = int(
                original_orders * demand_factor
            )

            distance = rng.integers(
                5, 101, order_count
            )

            speed = rng.integers(
                30, 51, order_count
            )

            service = rng.integers(
                10, 31, order_count
            )

            base_time = distance / speed * 60

            weather_delay = (
                weather + rng.uniform(0, 15, order_count)
            )

            vehicle_available = (
                rng.random(order_count) < vehicle_prob
            )

            waiting_time = np.where(
                vehicle_available, 0, 60
            )

            delivery_time = (
                base_time * traffic
                + weather_delay
                + service
                + waiting_time
            )

            on_time = (
                vehicle_available
                & (delivery_time <= delivery_target)
            )

            order_cost = (
                distance * 2
                + delivery_time * 0.5
                + waiting_time * 0.25
            )

            records.append({
                "Scenario": scenario,
                "Run": run,
                "Orders": order_count,
                "Average Delivery Time": np.mean(delivery_time),
                "On-Time Delivery (%)": np.mean(on_time) * 100,
                "Delayed Orders": np.sum(~on_time),
                "Operating Cost": np.sum(order_cost),
                "Vehicle Availability (%)": (
                    np.mean(vehicle_available) * 100
                )
            })

    results = pd.DataFrame(records)

    results.to_csv(
        RESULTS_DIR / "integrated_simulation_results.csv",
        index=False
    )

    summary = (
        results.groupby("Scenario")
        .mean(numeric_only=True)
        .round(2)
        .reset_index()
    )

    summary.to_csv(
        RESULTS_DIR / "integrated_scenario_summary.csv",
        index=False
    )

    # Scenario delivery-time chart
    plt.figure(figsize=(11, 6))
    plt.bar(
        summary["Scenario"],
        summary["Average Delivery Time"]
    )
    plt.title("Average Delivery Time by Scenario")
    plt.ylabel("Minutes")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(
        VIS_DIR / "07_integrated_scenario_delivery.png",
        dpi=300
    )
    plt.close()

    # On-time delivery chart
    plt.figure(figsize=(11, 6))
    plt.bar(
        summary["Scenario"],
        summary["On-Time Delivery (%)"]
    )
    plt.title("On-Time Delivery by Scenario")
    plt.ylabel("Percentage")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(
        VIS_DIR / "08_integrated_scenario_ontime.png",
        dpi=300
    )
    plt.close()

    print("\nSIMULATION COMPLETED")
    print(summary.to_string(index=False))

    return results, summary


if __name__ == "__main__":
    run_simulation()

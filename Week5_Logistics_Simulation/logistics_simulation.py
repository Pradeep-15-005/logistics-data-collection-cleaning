
# ============================================================
# WEEK 5: LOGISTICS OPERATIONS SIMULATION AND SCENARIO ANALYSIS
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
VISUALIZATION_DIR = BASE_DIR / "visualizations"

DATA_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
VISUALIZATION_DIR.mkdir(parents=True, exist_ok=True)

NUM_ORDERS = 1000
NUM_SIMULATIONS = 100

RANDOM_SEED = 42

# On-time delivery target in minutes
DELIVERY_TARGET = 180

# Initialize random number generator
rng = np.random.default_rng(RANDOM_SEED)

sns.set_theme(style="whitegrid")


# ============================================================
# 2. GENERATE SIMULATED LOGISTICS DATA
# ============================================================

def generate_dataset():

    data = {
        "order_id": range(1, NUM_ORDERS + 1),

        "distance_km": rng.integers(
            5, 101, NUM_ORDERS
        ),

        "service_time_min": rng.integers(
            10, 31, NUM_ORDERS
        ),

        "base_speed_kmph": rng.integers(
            30, 51, NUM_ORDERS
        )
    }

    df = pd.DataFrame(data)

    output_file = DATA_DIR / "simulation_orders.csv"

    df.to_csv(output_file, index=False)

    print("\nDataset created successfully!")
    print("Total original orders:", len(df))
    print("\nFirst five records:")
    print(df.head())

    print("\nDataset statistics:")
    print(df.describe())

    print("\nDataset saved:", output_file)

    return df


# ============================================================
# 3. DEFINE LOGISTICS SCENARIOS
# ============================================================

SCENARIOS = {

    "Normal Operations": {
        "traffic_factor": 1.0,
        "weather_delay": 0,
        "vehicle_probability": 0.95,
        "demand_factor": 1.0
    },

    "Heavy Traffic": {
        "traffic_factor": 1.5,
        "weather_delay": 0,
        "vehicle_probability": 0.95,
        "demand_factor": 1.0
    },

    "Bad Weather": {
        "traffic_factor": 1.2,
        "weather_delay": 30,
        "vehicle_probability": 0.95,
        "demand_factor": 1.0
    },

    "Limited Vehicles": {
        "traffic_factor": 1.0,
        "weather_delay": 0,
        "vehicle_probability": 0.65,
        "demand_factor": 1.0
    },

    "High Demand": {
        "traffic_factor": 1.2,
        "weather_delay": 0,
        "vehicle_probability": 0.95,
        "demand_factor": 1.5
    },

    "Combined Disruptions": {
        "traffic_factor": 1.5,
        "weather_delay": 30,
        "vehicle_probability": 0.65,
        "demand_factor": 1.5
    }
}


# ============================================================
# 4. LOGISTICS SIMULATION FUNCTION
# ============================================================

def run_simulation(df, scenario_name, settings, simulation_number):

    # --------------------------------------------------------
    # A. Calculate demand
    # --------------------------------------------------------

    demand_factor = settings["demand_factor"]

    number_of_orders = int(
        round(len(df) * demand_factor)
    )

    # Sample orders with replacement when demand increases
    sampled_indices = rng.integers(
        0, len(df), size=number_of_orders
    )

    demand_df = df.iloc[sampled_indices].reset_index(drop=True)

    # --------------------------------------------------------
    # B. Calculate base travel time
    # --------------------------------------------------------

    travel_time = (
        demand_df["distance_km"]
        / demand_df["base_speed_kmph"]
        * 60
    )

    # --------------------------------------------------------
    # C. Apply traffic delay
    # --------------------------------------------------------

    traffic_factor = settings["traffic_factor"]

    traffic_adjusted_time = (
        travel_time * traffic_factor
    )

    # --------------------------------------------------------
    # D. Apply weather delay
    # --------------------------------------------------------

    weather_delay = settings["weather_delay"]

    random_weather_delay = rng.uniform(
        0, 15, number_of_orders
    )

    total_weather_delay = (
        weather_delay + random_weather_delay
    )

    # --------------------------------------------------------
    # E. Calculate vehicle availability
    # --------------------------------------------------------

    vehicle_probability = settings["vehicle_probability"]

    vehicle_available = (
        rng.random(number_of_orders)
        < vehicle_probability
    )

    # Unavailable vehicles cause an additional waiting period
    waiting_time = np.where(
        vehicle_available,
        0,
        60
    )

    # --------------------------------------------------------
    # F. Calculate total delivery time
    # --------------------------------------------------------

    total_delivery_time = (
        traffic_adjusted_time
        + total_weather_delay
        + demand_df["service_time_min"].to_numpy()
        + waiting_time
    )

    # --------------------------------------------------------
    # G. Calculate on-time deliveries
    # --------------------------------------------------------

    on_time = (
        vehicle_available
        & (total_delivery_time <= DELIVERY_TARGET)
    )

    delayed_orders = int(
        np.sum(~on_time)
    )

    on_time_percentage = (
        np.mean(on_time) * 100
    )

    # --------------------------------------------------------
    # H. Calculate simulated operating cost
    # --------------------------------------------------------

    distance_cost = (
        demand_df["distance_km"].to_numpy() * 2
    )

    time_cost = (
        total_delivery_time * 0.5
    )

    waiting_cost = (
        waiting_time * 0.25
    )

    total_cost = np.sum(
        distance_cost + time_cost + waiting_cost
    )

    # --------------------------------------------------------
    # I. Store scenario results
    # --------------------------------------------------------

    result = {

        "Scenario": scenario_name,

        "Simulation Run": simulation_number,

        "Total Orders": number_of_orders,

        "Average Delivery Time (min)": round(
            float(np.mean(total_delivery_time)), 2
        ),

        "On-Time Delivery (%)": round(
            float(on_time_percentage), 2
        ),

        "Delayed Orders": delayed_orders,

        "Total Operating Cost": round(
            float(total_cost), 2
        ),

        "Vehicle Availability (%)": round(
            float(np.mean(vehicle_available) * 100), 2
        )
    }

    return result


# ============================================================
# 5. EXECUTE ALL SCENARIOS
# ============================================================

def execute_scenarios(df):

    all_results = []

    print("\n========================================")
    print("STARTING LOGISTICS SIMULATION")
    print("========================================")

    for scenario_name, settings in SCENARIOS.items():

        print("\nRunning scenario:", scenario_name)

        for run_number in range(1, NUM_SIMULATIONS + 1):

            result = run_simulation(
                df,
                scenario_name,
                settings,
                run_number
            )

            all_results.append(result)

        print(
            "Completed",
            NUM_SIMULATIONS,
            "simulation runs."
        )

    results_df = pd.DataFrame(all_results)

    # Save individual simulation results
    results_df.to_csv(
        RESULTS_DIR / "all_simulation_results.csv",
        index=False
    )

    print("\nAll scenarios completed!")

    return results_df


# ============================================================
# 6. CALCULATE SCENARIO SUMMARY
# ============================================================

def calculate_summary(results_df):

    metric_columns = [
        "Total Orders",
        "Average Delivery Time (min)",
        "On-Time Delivery (%)",
        "Delayed Orders",
        "Total Operating Cost",
        "Vehicle Availability (%)"
    ]

    summary_df = (
        results_df
        .groupby("Scenario")[metric_columns]
        .mean()
        .round(2)
        .reset_index()
    )

    # Save average results for each scenario
    summary_df.to_csv(
        RESULTS_DIR / "scenario_comparison.csv",
        index=False
    )

    # Calculate variation across simulation runs
    statistical_summary = (
        results_df
        .groupby("Scenario")[metric_columns]
        .agg(["mean", "std"])
        .round(2)
    )

    statistical_summary.to_csv(
        RESULTS_DIR / "statistical_summary.csv"
    )

    print("\n========================================")
    print("SCENARIO COMPARISON")
    print("========================================")

    print(summary_df.to_string(index=False))

    print("\nStatistical summary saved successfully.")

    return summary_df, statistical_summary


# ============================================================
# 7. GENERATE VISUALIZATIONS
# ============================================================

def generate_visualizations(summary_df):

    # --------------------------------------------------------
    # Chart 1: Average delivery time
    # --------------------------------------------------------

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=summary_df,
        x="Scenario",
        y="Average Delivery Time (min)"
    )

    plt.title("Average Delivery Time by Scenario")
    plt.xlabel("Logistics Scenario")
    plt.ylabel("Delivery Time (Minutes)")
    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()

    plt.savefig(
        VISUALIZATION_DIR / "01_average_delivery_time.png",
        dpi=300
    )

    plt.close()

    # --------------------------------------------------------
    # Chart 2: On-time delivery
    # --------------------------------------------------------

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=summary_df,
        x="Scenario",
        y="On-Time Delivery (%)"
    )

    plt.title("On-Time Delivery Performance")
    plt.xlabel("Logistics Scenario")
    plt.ylabel("On-Time Delivery (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()

    plt.savefig(
        VISUALIZATION_DIR / "02_on_time_delivery.png",
        dpi=300
    )

    plt.close()

    # --------------------------------------------------------
    # Chart 3: Operating cost
    # --------------------------------------------------------

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=summary_df,
        x="Scenario",
        y="Total Operating Cost"
    )

    plt.title("Total Operating Cost by Scenario")
    plt.xlabel("Logistics Scenario")
    plt.ylabel("Simulated Operating Cost")
    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()

    plt.savefig(
        VISUALIZATION_DIR / "03_operating_cost.png",
        dpi=300
    )

    plt.close()

    # --------------------------------------------------------
    # Chart 4: Vehicle availability
    # --------------------------------------------------------

    plt.figure(figsize=(12, 6))

    sns.barplot(
        data=summary_df,
        x="Scenario",
        y="Vehicle Availability (%)"
    )

    plt.title("Vehicle Availability by Scenario")
    plt.xlabel("Logistics Scenario")
    plt.ylabel("Available Vehicles (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")

    plt.tight_layout()

    plt.savefig(
        VISUALIZATION_DIR / "04_vehicle_availability.png",
        dpi=300
    )

    plt.close()

    print("\nAll four charts generated successfully!")


# ============================================================
# 8. VALIDATE SIMULATION RESULTS
# ============================================================

def validate_results(results_df, summary_df):

    print("\n========================================")
    print("VALIDATION CHECKS")
    print("========================================")

    assert len(SCENARIOS) == 6, (
        "There should be six scenarios."
    )

    assert len(results_df) == (
        len(SCENARIOS) * NUM_SIMULATIONS
    ), "Unexpected number of simulation records."

    assert results_df["On-Time Delivery (%)"].between(
        0, 100
    ).all(), "Invalid on-time delivery percentage."

    assert results_df["Vehicle Availability (%)"].between(
        0, 100
    ).all(), "Invalid vehicle availability."

    assert (
        results_df["Total Operating Cost"] > 0
    ).all(), "Operating cost must be positive."

    high_demand = summary_df[
        summary_df["Scenario"] == "High Demand"
    ]

    combined = summary_df[
        summary_df["Scenario"] == "Combined Disruptions"
    ]

    assert int(high_demand["Total Orders"].iloc[0]) == 1500

    assert int(combined["Total Orders"].iloc[0]) == 1500

    print("PASS: Six scenarios available.")
    print("PASS: All simulation runs completed.")
    print("PASS: High demand uses 1500 orders.")
    print("PASS: Combined disruptions uses 1500 orders.")
    print("PASS: Delivery percentages are valid.")
    print("PASS: Vehicle availability is valid.")
    print("PASS: Operating costs are positive.")

    print("\nALL VALIDATION CHECKS PASSED!")


# ============================================================
# 9. PRINT FINAL PROJECT SUMMARY
# ============================================================

def display_final_summary(summary_df):

    fastest = summary_df.loc[
        summary_df["Average Delivery Time (min)"].idxmin()
    ]

    best_on_time = summary_df.loc[
        summary_df["On-Time Delivery (%)"].idxmax()
    ]

    lowest_cost = summary_df.loc[
        summary_df["Total Operating Cost"].idxmin()
    ]

    print("\n========================================")
    print("FINAL LOGISTICS SIMULATION SUMMARY")
    print("========================================")

    print(
        "\nFastest scenario:",
        fastest["Scenario"]
    )

    print(
        "Best on-time delivery scenario:",
        best_on_time["Scenario"]
    )

    print(
        "Lowest total operating cost scenario:",
        lowest_cost["Scenario"]
    )

    print("\nGenerated project files:")

    print(
        DATA_DIR / "simulation_orders.csv"
    )

    print(
        RESULTS_DIR / "all_simulation_results.csv"
    )

    print(
        RESULTS_DIR / "scenario_comparison.csv"
    )

    print(
        RESULTS_DIR / "statistical_summary.csv"
    )

    print("\nVisualization folder:")
    print(VISUALIZATION_DIR)

    print("\nWEEK 5 PROJECT EXECUTION COMPLETED!")


# ============================================================
# 10. MAIN PROGRAM
# ============================================================

def main():

    # Generate original dataset
    df = generate_dataset()

    # Execute all six scenarios, 100 times each
    results_df = execute_scenarios(df)

    # Calculate scenario averages and variability
    summary_df, statistical_summary = calculate_summary(
        results_df
    )

    # Generate four charts
    generate_visualizations(summary_df)

    # Validate outputs
    validate_results(
        results_df,
        summary_df
    )

    # Display final summary
    display_final_summary(summary_df)


# Start the program
if __name__ == "__main__":
    main()


# WEEK 4: SUPPLY CHAIN NETWORK OPTIMIZATION
# Method: Linear Programming
# Library: PuLP

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pulp


# ------------------------------------------------
# 1. PROJECT DIRECTORIES
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
CHARTS_DIR = BASE_DIR / "visualizations"

for folder in [DATA_DIR, RESULTS_DIR, CHARTS_DIR]:
    folder.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------
# 2. DEFINE THE LOGISTICS NETWORK
# ------------------------------------------------

warehouses = ["A", "B", "C"]

regions = [
    "Region 1",
    "Region 2",
    "Region 3",
    "Region 4"
]

# Maximum available units at each warehouse
supply = {
    "A": 180,
    "B": 220,
    "C": 160
}

# Required units at each customer region
demand = {
    "Region 1": 120,
    "Region 2": 150,
    "Region 3": 100,
    "Region 4": 140
}

# Simulated transportation cost per unit
cost = {
    ("A", "Region 1"): 4,
    ("A", "Region 2"): 6,
    ("A", "Region 3"): 9,
    ("A", "Region 4"): 7,

    ("B", "Region 1"): 5,
    ("B", "Region 2"): 4,
    ("B", "Region 3"): 6,
    ("B", "Region 4"): 8,

    ("C", "Region 1"): 8,
    ("C", "Region 2"): 5,
    ("C", "Region 3"): 4,
    ("C", "Region 4"): 6
}

# Delivery time in days
delivery_time = {
    ("A", "Region 1"): 1,
    ("A", "Region 2"): 2,
    ("A", "Region 3"): 3,
    ("A", "Region 4"): 4,

    ("B", "Region 1"): 2,
    ("B", "Region 2"): 1,
    ("B", "Region 3"): 2,
    ("B", "Region 4"): 3,

    ("C", "Region 1"): 3,
    ("C", "Region 2"): 2,
    ("C", "Region 3"): 1,
    ("C", "Region 4"): 2
}


# ------------------------------------------------
# 3. SAVE INPUT DATA
# ------------------------------------------------

supply_df = pd.DataFrame(
    list(supply.items()),
    columns=["Warehouse", "Capacity"]
)

demand_df = pd.DataFrame(
    list(demand.items()),
    columns=["Region", "Demand"]
)

route_df = pd.DataFrame([
    {
        "Warehouse": w,
        "Region": r,
        "Cost_Per_Unit": cost[(w, r)],
        "Delivery_Days": delivery_time[(w, r)]
    }
    for w in warehouses
    for r in regions
])

supply_df.to_csv(DATA_DIR / "warehouse_capacity.csv", index=False)
demand_df.to_csv(DATA_DIR / "regional_demand.csv", index=False)
route_df.to_csv(DATA_DIR / "route_information.csv", index=False)

print("Input data prepared successfully.")

print("\nTotal supply:", sum(supply.values()))
print("Total demand:", sum(demand.values()))


# ------------------------------------------------
# 4. DEFINE OPTIMIZATION FUNCTION
# ------------------------------------------------

def optimize_network(max_delivery_days, scenario_name):

    # Create a minimization problem
    model = pulp.LpProblem(
        scenario_name,
        pulp.LpMinimize
    )

    # Decision variables: units shipped on each route
    x = {
    warehouse: {
        region: pulp.LpVariable(
            f"x_{warehouse}_{region}",
            lowBound=0,
            cat="Continuous"
        )
        for region in regions
    }
    for warehouse in warehouses
        }

    # Objective: minimize total transportation cost
    model += pulp.lpSum(
        cost[(w, r)] * x[w][r]
        for w in warehouses
        for r in regions
    ), "Total_Transportation_Cost"

    # Constraint 1: warehouse capacity
    for w in warehouses:
        model += (
            pulp.lpSum(x[w][r] for r in regions)
            <= supply[w],
            f"Capacity_{w}"
        )

    # Constraint 2: satisfy regional demand
    for r in regions:
        model += (
            pulp.lpSum(x[w][r] for w in warehouses)
            == demand[r],
            f"Demand_{r.replace(' ', '_')}"
        )

    # Constraint 3: prohibit routes exceeding time limit
    for w in warehouses:
        for r in regions:
            if delivery_time[(w, r)] > max_delivery_days:
                model += (
                    x[w][r] == 0,
                    f"Route_Limit_{w}_{r.replace(' ', '_')}"
                )

    # Solve using the available PuLP CBC solver
    solver = pulp.PULP_CBC_CMD(msg=False)
    model.solve(solver)

    status = pulp.LpStatus[model.status]

    print(f"\n{scenario_name}")
    print("Solver status:", status)

    if status != "Optimal":
        print("No optimal solution was found.")
        return None

    # Collect nonzero shipment quantities
    allocations = []

    for w in warehouses:
        for r in regions:

            quantity = pulp.value(x[w][r])

            if quantity is not None and quantity > 0.000001:
                allocations.append({
                    "Warehouse": w,
                    "Region": r,
                    "Units_Shipped": quantity,
                    "Cost_Per_Unit": cost[(w, r)],
                    "Delivery_Days": delivery_time[(w, r)],
                    "Total_Cost": (
                        quantity * cost[(w, r)]
                    )
                })

    allocation_df = pd.DataFrame(allocations)

    total_cost = pulp.value(model.objective)

    # Calculate used warehouse capacity
    warehouse_usage = (
        allocation_df.groupby("Warehouse")["Units_Shipped"]
        .sum()
        .reindex(warehouses, fill_value=0)
    )

    utilization = (
        warehouse_usage
        / pd.Series(supply)
        * 100
    )

    summary = {
        "Scenario": scenario_name,
        "Max_Delivery_Days": max_delivery_days,
        "Solver_Status": status,
        "Total_Transportation_Cost": total_cost,
        "Total_Units_Shipped": allocation_df[
            "Units_Shipped"
        ].sum(),
        "Average_Delivery_Days": (
            allocation_df["Units_Shipped"]
            * allocation_df["Delivery_Days"]
        ).sum() / allocation_df["Units_Shipped"].sum()
    }

    # Save scenario outputs
    allocation_df.to_csv(
        RESULTS_DIR / f"{scenario_name}_allocations.csv",
        index=False
    )

    return allocation_df, summary, utilization


# ------------------------------------------------
# 5. RUN TWO DIFFERENT SCENARIOS
# ------------------------------------------------

# Scenario 1: Routes up to 3 days are allowed
scenario_1 = optimize_network(
    max_delivery_days=3,
    scenario_name="Scenario_1"
)

# Scenario 2: Only routes up to 2 days are allowed
scenario_2 = optimize_network(
    max_delivery_days=2,
    scenario_name="Scenario_2"
)


# ------------------------------------------------
# 6. COMPARE SCENARIOS
# ------------------------------------------------

successful_scenarios = []

for result in [scenario_1, scenario_2]:
    if result is not None:
        successful_scenarios.append(result[1])

if not successful_scenarios:
    raise RuntimeError("No feasible optimization solution found.")

comparison_df = pd.DataFrame(successful_scenarios)

comparison_df.to_csv(
    RESULTS_DIR / "scenario_comparison.csv",
    index=False
)

print("\nSCENARIO COMPARISON")
print(comparison_df.to_string(index=False))


# ------------------------------------------------
# 7. CREATE ALLOCATION VISUALIZATION
# ------------------------------------------------

if scenario_1 is not None:

    allocation_df = scenario_1[0]

    pivot_df = allocation_df.pivot_table(
        index="Warehouse",
        columns="Region",
        values="Units_Shipped",
        aggfunc="sum",
        fill_value=0
    )

    pivot_df = pivot_df.reindex(
        index=warehouses,
        columns=regions,
        fill_value=0
    )

    plt.figure(figsize=(10, 6))

    sns.heatmap(
        pivot_df,
        annot=True,
        fmt=".0f",
        cmap="Blues"
    )

    plt.title("Optimal Shipment Allocation")
    plt.xlabel("Customer Regions")
    plt.ylabel("Warehouses")
    plt.tight_layout()

    plt.savefig(
        CHARTS_DIR / "01_optimal_allocation_heatmap.png"
    )

    plt.close()


# ------------------------------------------------
# 8. SCENARIO COST COMPARISON GRAPH
# ------------------------------------------------

plt.figure(figsize=(9, 5))

sns.barplot(
    data=comparison_df,
    x="Scenario",
    y="Total_Transportation_Cost"
)

plt.title("Transportation Cost Comparison")
plt.xlabel("Scenario")
plt.ylabel("Total Transportation Cost")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "02_scenario_cost_comparison.png"
)

plt.close()


# ------------------------------------------------
# 9. WAREHOUSE UTILIZATION GRAPH
# ------------------------------------------------

if scenario_1 is not None:

    utilization = scenario_1[2]

    plt.figure(figsize=(8, 5))

    sns.barplot(
        x=utilization.index,
        y=utilization.values
    )

    plt.title("Warehouse Capacity Utilization")
    plt.xlabel("Warehouse")
    plt.ylabel("Capacity Used (%)")

    plt.ylim(0, 110)
    plt.tight_layout()

    plt.savefig(
        CHARTS_DIR / "03_warehouse_utilization.png"
    )

    plt.close()


# ------------------------------------------------
# 10. FINAL OUTPUT
# ------------------------------------------------

print("\nPROJECT COMPLETED SUCCESSFULLY")

print("Input data saved in:", DATA_DIR)
print("Optimization results saved in:", RESULTS_DIR)
print("Visualizations saved in:", CHARTS_DIR)


from pathlib import Path
import pandas as pd
import pulp

BASE_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

warehouses = ["A", "B", "C"]
regions = ["Region 1", "Region 2", "Region 3", "Region 4"]

capacity = {
    "A": 180,
    "B": 220,
    "C": 160
}

demand = {
    "Region 1": 120,
    "Region 2": 150,
    "Region 3": 100,
    "Region 4": 140
}

# Hypothetical transportation cost per unit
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


def run_optimization():

    model = pulp.LpProblem(
        "Logistics_Cost_Optimization",
        pulp.LpMinimize
    )

    # Decision variables: units sent from each warehouse
    # to each region.
    x = pulp.LpVariable.dicts(
        "Shipment",
        (warehouses, regions),
        lowBound=0,
        cat="Continuous"
    )

    # Objective: minimize total transportation cost
    model += pulp.lpSum(
        cost[(w, r)] * x[w][r]
        for w in warehouses
        for r in regions
    )

    # Warehouse capacity constraints
    for w in warehouses:
        model += (
            pulp.lpSum(x[w][r] for r in regions)
            <= capacity[w]
        )

    # Regional demand constraints
    for r in regions:
        model += (
            pulp.lpSum(x[w][r] for w in warehouses)
            == demand[r]
        )

    model.solve(pulp.PULP_CBC_CMD(msg=False))

    status = pulp.LpStatus[model.status]

    print("Optimization status:", status)

    if status != "Optimal":
        raise RuntimeError(
            "Optimization did not find an optimal solution."
        )

    rows = []

    for w in warehouses:
        for r in regions:
            rows.append({
                "Warehouse": w,
                "Region": r,
                "Units Shipped": pulp.value(x[w][r]),
                "Unit Cost": cost[(w, r)],
                "Total Cost": (
                    pulp.value(x[w][r]) * cost[(w, r)]
                )
            })

    allocation = pd.DataFrame(rows)

    allocation.to_csv(
        RESULTS_DIR / "optimal_allocation.csv",
        index=False
    )

    total_cost = pulp.value(model.objective)

    print("\nOptimal allocation:")
    print(allocation.to_string(index=False))

    print("\nMinimum simulated transportation cost:", total_cost)

    return allocation, total_cost


if __name__ == "__main__":
    run_optimization()

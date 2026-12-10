# Week 4: Supply Chain Network Optimization Using Python

## Project Overview

This project focuses on optimizing a supply chain distribution network using Python and Linear Programming.

The objective is to minimize total transportation costs while satisfying regional demand, respecting warehouse supply capacities, and considering delivery-time restrictions.

The optimization model is implemented using the **PuLP** library in Python.

## Objectives

- Minimize total transportation costs.
- Allocate products efficiently from warehouses to regions.
- Meet the demand of every destination region.
- Respect warehouse supply capacities.
- Consider delivery-time restrictions.
- Compare optimization results under different delivery-time scenarios.

## Problem Description

The project considers a hypothetical logistics network consisting of:

- **3 warehouses:** Warehouse A, Warehouse B, Warehouse C.
- **4 destination regions:** Region 1, Region 2, Region 3, Region 4.

Each warehouse has a limited supply capacity, and each region has a specific demand.

The model determines the optimal quantity of products to transport from each warehouse to each region.

> **Note:** Warehouse capacities, regional demands, transportation costs, and delivery times used in this project are simulated example values. They are not actual Olist dataset measurements.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PuLP | Linear programming optimization |
| Pandas | Data handling and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| VS Code | Development environment |
| Git and GitHub | Version control |

## Mathematical Formulation

### Decision Variable

Let:

`x[i,j]` = Quantity transported from warehouse `i` to region `j`.

### Objective Function

Minimize total transportation cost:

`Minimize Z = Σ Σ (c[i,j] × x[i,j])`

Where:
- `c[i,j]` represents the transportation cost per unit.
- `x[i,j]` represents the quantity transported.

### Constraints

1. **Warehouse Capacity:** Total shipments from each warehouse must not exceed its supply capacity.

2. **Demand Satisfaction:** Each region must receive its required demand.

3. **Delivery-Time Restriction:** Shipments on routes exceeding the selected maximum delivery time are not allowed.

4. **Non-Negativity:** Shipment quantities cannot be negative.

## Project Scenarios

Two optimization scenarios are considered:

| Scenario | Maximum Delivery Time |
|---|---:|
| Scenario 1 | 3 days |
| Scenario 2 | 2 days |

The results are compared to understand how stricter delivery-time requirements affect transportation cost and warehouse utilization.

## Project Structure

```text
Week4_Supply_Chain_Optimization/
│
├── data/
│   ├── warehouse_supply.csv
│   ├── regional_demand.csv
│   ├── transportation_costs.csv
│   └── delivery_times.csv
│
├── results/
│   ├── scenario_1_allocation.csv
│   ├── scenario_2_allocation.csv
│   └── scenario_comparison.csv
│
├── visualizations/
│   ├── 01_optimal_allocation_heatmap.png
│   ├── 02_scenario_cost_comparison.png
│   └── 03_warehouse_utilization.png
│
├── report/
│   └── Week_4_Report.docx
│
├── supply_chain_optimization.py
├── requirements.txt
└── README.md
```

*The files listed above are the intended output structure; verify that each file has actually been generated before submission.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Pradeep-15-005/logistics-data-collection-cleaning.git
```

### 2. Navigate to the Week 4 Folder

```bash
cd logistics-data-collection-cleaning/Week4_Supply_Chain_Optimization
```

### 3. Install Required Libraries

```bash
py -m pip install -r requirements.txt
```

### 4. Run the Optimization Program

```bash
py supply_chain_optimization.py
```

## Expected Outputs

After successful execution, the program should generate:

- Optimal shipment allocation for Scenario 1.
- Optimal shipment allocation for Scenario 2.
- Transportation cost comparison.
- Warehouse utilization analysis.
- Allocation heatmap.
- Scenario cost comparison chart.
- Warehouse utilization chart.

Actual numerical results should be taken from the generated CSV files and terminal output.

## Results Analysis

The optimization results help identify:

- Which warehouse should supply each region.
- How much quantity should be transported.
- Whether all regional demand can be satisfied.
- How delivery-time restrictions affect total transportation cost.
- How efficiently warehouse capacities are utilized.

The two scenarios demonstrate the trade-off between transportation cost and delivery speed.

## Real-World Applications

This optimization approach can be applied to:

- E-commerce distribution networks.
- Warehouse allocation planning.
- Retail supply chain management.
- Transportation cost reduction.
- Regional inventory distribution.
- Logistics and delivery planning.

## Limitations

- The input data is simulated.
- The model focuses on transportation cost and delivery-time restrictions.
- Vehicle capacity, fuel consumption, traffic, and handling costs are not included.
- Demand and supply are treated as fixed values.

## Future Improvements

- Use real transportation cost and delivery-time datasets.
- Include vehicle capacity and fuel costs.
- Add warehouse operating costs.
- Consider uncertain demand and supply.
- Explore multi-objective optimization.
- Integrate real-time delivery information.

## Conclusion

This project demonstrates how Python-based Linear Programming can support supply chain network optimization.

By applying PuLP, the model identifies shipment allocations that minimize transportation costs while satisfying supply, demand, and delivery-time constraints.

The comparison of two delivery-time scenarios provides insight into the relationship between logistics cost and delivery performance.

## Author

**B.Tech Computer Science and Engineering Student**

**Internship Project:** Logistics Data Science Analyst  
**Week:** 4  
**Project:** Supply Chain Network Optimization Using Python
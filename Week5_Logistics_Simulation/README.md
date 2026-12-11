# Week 5: Simulation and Scenario Analysis for Logistics Operations

## Project Overview

This project develops a Python-based logistics operations simulation model to study how different operating conditions affect delivery performance.

The simulation compares six scenarios: normal operations, heavy traffic, bad weather, limited vehicle availability, high delivery demand, and combined disruptions.

The objective is to understand the effects of operational changes on delivery time, on-time delivery performance, operating costs, and vehicle availability.

## Objectives

- Simulate logistics delivery operations.
- Study different operational scenarios.
- Analyze traffic and weather disruptions.
- Evaluate vehicle availability.
- Compare delivery performance across scenarios.
- Provide recommendations for logistics improvement.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code
- Git and GitHub

## Simulation Methodology

The project uses simulated delivery-order data and random sampling to model different operating conditions.

A fixed random seed is used to support reproducibility.

The model calculates delivery time, vehicle availability, delayed orders, on-time delivery percentage, and simulated operating cost.

## Scenarios

1. Normal Operations
2. Heavy Traffic
3. Bad Weather
4. Limited Vehicles
5. High Demand
6. Combined Disruptions

## Project Structure

```text
Week5_Logistics_Simulation/
│
├── data/
│   └── simulation_orders.csv
│
├── results/
│   ├── scenario_comparison.csv
│   └── statistical_summary.csv
│
├── visualizations/
│   ├── 01_average_delivery_time.png
│   ├── 02_on_time_delivery.png
│   ├── 03_operating_cost.png
│   └── 04_vehicle_utilization.png
│
├── report/
│   └── Week_5_Logistics_Simulation_Report.docx
│
├── logistics_simulation.py
├── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
py -m pip install -r requirements.txt
```

Run the simulation:

```bash
py logistics_simulation.py
```

## Expected Outputs

- Simulated delivery-order dataset.
- Scenario comparison CSV.
- Statistical summary CSV.
- Delivery-time comparison chart.
- On-time delivery chart.
- Operating-cost chart.
- Vehicle utilization chart.

## Results and Analysis

The results are used to compare how changes in traffic, weather, vehicle availability, and demand influence delivery operations.

All numerical inputs and outputs are generated from a hypothetical simulation model and should not be interpreted as actual logistics company performance.

## Limitations

- The simulation uses hypothetical input data.
- It does not model actual road networks or route selection.
- Vehicle availability is independently sampled for each order.
- Shared vehicle scheduling and queueing are not implemented.
- Operating costs are based on simplified assumptions.

## Conclusion

This project demonstrates how Python-based simulation and scenario analysis can help evaluate logistics operations.

The results provide a foundation for understanding delivery delays, vehicle availability, operating costs, and operational disruptions.

## Internship Task

**Week:** 5  
**Project:** Simulation and Scenario Analysis for Logistics Operations  
**Domain:** Logistics Data Science
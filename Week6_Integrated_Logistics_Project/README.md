# Week 6: Integrated Data Science Project for Logistics Efficiency Improvement

## Project Overview

This project integrates data cleaning, exploratory data analysis, demand forecasting, supply chain optimization, and logistics simulation to study logistics efficiency using Python.

The project uses the Brazilian E-Commerce Public Dataset (Olist) for historical order and delivery analysis. Hypothetical transportation costs, warehouse capacities, and scenario assumptions are used where the original dataset does not provide the required information.

## Objectives

- Prepare and validate logistics order data.
- Analyze order patterns, delivery performance, delays, and freight charges.
- Forecast weekly order demand using machine learning.
- Optimize a hypothetical warehouse-to-region distribution network.
- Simulate different logistics operating conditions.
- Develop recommendations based on the combined analysis.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- PuLP
- VS Code
- Git and GitHub

## Project Structure

```text
Week6_Integrated_Logistics_Project/
├── data/
├── notebooks/
├── src/
│   ├── __init__.py
│   ├── data_preparation.py
│   ├── eda.py
│   ├── forecasting.py
│   ├── optimization.py
│   └── simulation.py
├── results/
├── visualizations/
├── report/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Install the dependencies:

```bash
py -m pip install -r requirements.txt
```

## Execution

Run the integrated project:

```bash
py main.py
```

## Methodology

1. Load and validate the cleaned Olist logistics dataset.
2. Perform exploratory analysis and generate charts.
3. Forecast weekly order demand using a Random Forest regression model.
4. Optimize a hypothetical supply chain distribution network using PuLP.
5. Simulate six logistics scenarios with 100 runs per scenario.
6. Compare performance metrics and prepare recommendations.

## Outputs

The project generates:

- Validated logistics order data.
- Forecast comparison and evaluation metrics.
- Optimal warehouse allocation.
- Simulation results and scenario summaries.
- Eight visualization charts.

## Data and Assumptions

Historical order analysis uses Olist data. Optimization and simulation inputs are illustrative assumptions and are not actual company operating records. Forecast performance should be evaluated using the generated test results and an appropriate baseline.

## Conclusion

The integrated project demonstrates how multiple data science techniques can be combined to examine logistics efficiency, forecast demand, optimize hypothetical distribution decisions, and assess operational scenarios.

The recommendations should be interpreted in light of the available data and model limitations.
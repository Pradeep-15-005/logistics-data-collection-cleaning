# Logistics Data Collection and Cleaning

A Python-based data collection and cleaning project focused on logistics and e-commerce order data.

## Project Overview

This project uses the Brazilian E-Commerce Public Dataset by Olist to understand data collection, data quality issues, data preprocessing and logistics delivery performance.

The project uses Python, Pandas and NumPy to clean order and order-item datasets and generate analysis-ready CSV files.

## Objectives

- Collect publicly available logistics-related data.
- Import datasets using Python.
- Identify missing values and duplicate records.
- Standardize date and numerical formats.
- Calculate delivery duration and delivery delays.
- Generate cleaned datasets and an audit report.

## Technologies Used

- Python 3
- Pandas
- NumPy
- Visual Studio Code
- Git and GitHub

## Dataset

**Brazilian E-Commerce Public Dataset by Olist**

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset includes order information, delivery timestamps, order items and freight values.

The dataset is not included in this repository. Download it separately from the source.

## Project Structure

```text
logistics-data-collection-cleaning/
├── clean_logistics.py
├── README.md
├── .gitignore
├── reports/
├── results/
└── data/
    ├── raw/
    └── processed/
```

## Installation

Install Python 3 and the required libraries:

```bash
py -m pip install pandas numpy
```

## How to Run

1. Download and extract the Olist dataset.
2. Place the CSV files inside `data/raw/`.
3. Run the following command:

```bash
py clean_logistics.py --input-dir data/raw --output-dir data/processed
```

## Cleaning Operations

- Duplicate record removal.
- Missing-value identification.
- Timestamp standardization.
- Invalid numerical value handling.
- Delivery duration calculation.
- Delivery delay calculation.
- Order-item aggregation.
- Order-level dataset generation.

## Execution Results

Results obtained from the executed cleaning pipeline:

| Metric | Result |
|---|---:|
| Cleaned orders | 99,441 |
| Delivered orders | 96,478 |
| Average delivery duration | 12.56 days |
| Late deliveries | 7,827 |
| Duplicate order IDs removed | 0 |
| Invalid purchase dates removed | 0 |

## Output Files

- `cleaned_logistics_orders.csv`
- `cleaned_order_items.csv`
- `cleaning_audit_and_metrics.json`

## Key Learning Outcomes

- Working with real-world datasets.
- Data collection and preprocessing.
- Handling missing and duplicate data.
- Python data manipulation using Pandas.
- Creating reproducible data-cleaning workflows.
- Understanding logistics delivery performance.

## Author

B.Tech Computer Science Engineering Student

## Acknowledgement

Dataset provided by Olist through Kaggle. Refer to the original dataset page for its CC BY-NC-SA 4.0 license and attribution requirements.
# Logistics Data Collection and Cleaning

**A Python-based data science project for collecting, preprocessing, cleaning and analyzing logistics and e-commerce order data.**

## About the Project

This project focuses on data collection and cleaning strategies in the logistics domain using the Brazilian E-Commerce Public Dataset by Olist.

The project uses Python, Pandas and NumPy to process order and order-item datasets, identify data quality issues and generate analysis-ready datasets.

## Objectives

- Understand logistics data collection strategies.
- Import publicly available logistics datasets.
- Identify missing values and duplicate records.
- Handle invalid values and standardize date formats.
- Calculate delivery duration and delivery delays.
- Generate cleaned datasets and data quality reports.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project hosting |

## Dataset

**Brazilian E-Commerce Public Dataset by Olist**

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains information about customers, sellers, orders, products, payments, reviews and deliveries.

The dataset is not included in this repository. Download it separately from the original source.

## Project Workflow

1. Dataset selection and collection.
2. Dataset import using Python.
3. Data inspection and quality assessment.
4. Missing-value analysis.
5. Duplicate record checking.
6. Date and numerical value processing.
7. Delivery duration and delay calculation.
8. Export cleaned datasets.
9. Generate an audit and metrics report.

## Data Cleaning Methods

- Duplicate order ID checking.
- Exact duplicate order-item record checking.
- Missing-value identification.
- Timestamp conversion.
- Invalid numerical value handling.
- Delivery duration calculation.
- Delivery delay calculation.
- Order-item aggregation.

## Project Execution

### 1. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 2. Download the dataset

Download and extract the Olist dataset from Kaggle.

Place the required CSV files inside:

```text
data/raw/
```

### 3. Run the Python script

```bash
py clean_logistics.py --input-dir data/raw --output-dir data/processed
```

## Execution Results

The following results were obtained from the successful execution of the cleaning script.

| Metric | Result |
|---|---:|
| Total cleaned orders | 99,441 |
| Delivered orders | 96,478 |
| Average delivery duration | 12.56 days |
| Late deliveries | 7,827 |
| Duplicate order IDs removed | 0 |
| Invalid purchase timestamps removed | 0 |
| Order-item records | 112,650 |

The late-delivery count represents orders delivered after their estimated delivery dates, according to the cleaning script.

## Generated Output Files

- `cleaned_logistics_orders.csv`
- `cleaned_order_items.csv`
- `cleaning_audit_and_metrics.json`

## Key Learning Outcomes

- Working with real-world datasets.
- Data collection and preprocessing.
- Missing-value and duplicate-data analysis.
- Python programming with Pandas and NumPy.
- Building reproducible data-cleaning workflows.
- Understanding logistics delivery performance.

## Future Improvements

- Exploratory Data Analysis (EDA).
- Delivery performance visualization.
- Customer and seller performance analysis.
- Logistics delay prediction using Machine Learning.
- Interactive Power BI dashboard.

## Author

**B. Pradeep Kumar**

B.Tech Computer Science Engineering

## Acknowledgement

Dataset provided by Olist through Kaggle. Dataset attribution and usage are subject to its original CC BY-NC-SA 4.0 license.
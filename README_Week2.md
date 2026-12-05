# Week 2 - Logistics Exploratory Data Analysis

This folder contains the Week 2 EDA deliverables built from the cleaned Week 1 Olist datasets.

## Input files required

Place these two files in your repository's `data/processed/` folder:

- `cleaned_logistics_orders.csv`
- `cleaned_order_items.csv`

The dataset files are not included in this package. Keep the original dataset attribution and license terms.

## Install dependencies

```bash
py -m pip install -r requirements.txt
```

## Run the analysis

From the project root:

```bash
py eda_logistics.py --input-dir data/processed --output-dir visualizations --report-dir results
```

## Outputs

- Seven PNG visualizations in `visualizations/`
- `results/week2_eda_metrics.json`
- `Week_2_Logistics_EDA_Report.docx`

## Charts

1. Order status distribution
2. Delivery duration histogram
3. Delivery duration box plot
4. Monthly order trend
5. Freight value vs delivery duration scatter plot
6. Correlation heatmap
7. Freight value distribution

## Important interpretation notes

- Delivery-duration calculations use delivered orders with valid non-negative `delivery_days`.
- A positive `delivery_delay_days` value is treated as late delivery.
- The scatter plot uses a reproducible random sample of up to 5,000 points for readability.
- Correlation does not prove causation.
- The report documents the data limitations and notes the recalculated late-delivery count.

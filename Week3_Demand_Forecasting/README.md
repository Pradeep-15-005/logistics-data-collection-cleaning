
# Week 3 - Logistics Demand Forecasting

## Objective
To develop a machine-learning model that predicts future
weekly logistics demand using historical order data.

## Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Dataset
Cleaned Olist logistics orders dataset.

The dataset is stored outside this Week 3 folder at:
`../data/processed/cleaned_logistics_orders.csv`

## Methodology
1. Load and preprocess historical order data.
2. Aggregate orders into weekly demand.
3. Create lag and rolling-average features.
4. Split data chronologically into training and testing sets.
5. Train a Random Forest Regression model.
6. Compare it with a previous-week baseline.
7. Evaluate using MAE, RMSE, and R2.
8. Forecast the next four weeks.

## Run the Project

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

Run:

```bash
py demand_forecasting.py
```

## Outputs
- Weekly demand dataset
- Model evaluation metrics
- Actual vs predicted results
- Feature importance
- Four-week demand forecast
- Visualizations
- Project report

## Note
The final incomplete historical period is excluded
from the modeling period to avoid distorting demand patterns.

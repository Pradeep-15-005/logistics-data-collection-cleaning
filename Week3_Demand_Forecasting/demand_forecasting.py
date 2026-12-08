
# WEEK 3: LOGISTICS DEMAND FORECASTING
# Dataset: Olist cleaned logistics orders
# Model: Random Forest Regression

from pathlib import Path
import json

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# --------------------------------------------------
# 1. SET PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned_logistics_orders.csv"
)

RESULTS_DIR = BASE_DIR / "results"
CHARTS_DIR = BASE_DIR / "visualizations"

RESULTS_DIR.mkdir(exist_ok=True)
CHARTS_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}\n"
        "Check the CSV filename and folder location."
    )

df = pd.read_csv(DATA_FILE)

print("Dataset loaded successfully.")
print("Dataset shape:", df.shape)
print(df.head())


# --------------------------------------------------
# 3. PREPROCESS DATA
# --------------------------------------------------

df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"],
    errors="coerce",
    utc=True
)

df = df.dropna(subset=["order_purchase_timestamp"])

print("\nMissing purchase timestamps:",
      df["order_purchase_timestamp"].isna().sum())

print("Date range:",
      df["order_purchase_timestamp"].min(),
      "to",
      df["order_purchase_timestamp"].max())


# --------------------------------------------------
# 4. AGGREGATE ORDERS INTO WEEKLY DEMAND
# --------------------------------------------------

weekly_demand = (
    df.set_index("order_purchase_timestamp")
      .resample("W-MON")
      .size()
)

weekly_demand.name = "demand"

# Exclude the early sparse starting period and
# the incomplete final period of the dataset.
weekly_demand = weekly_demand.loc[
    "2017-01-09":"2018-08-27"
]

weekly_demand = weekly_demand.asfreq("W-MON", fill_value=0)

weekly_df = weekly_demand.reset_index()
weekly_df.columns = ["week", "demand"]

weekly_df.to_csv(
    RESULTS_DIR / "weekly_demand.csv",
    index=False
)

print("\nWeekly demand summary:")
print(weekly_df["demand"].describe())

print("Number of weeks:", len(weekly_df))


# --------------------------------------------------
# 5. VISUALIZE HISTORICAL WEEKLY DEMAND
# --------------------------------------------------

plt.figure(figsize=(12, 5))
plt.plot(
    weekly_df["week"],
    weekly_df["demand"],
    marker="o",
    linewidth=1.5
)
plt.title("Historical Weekly Logistics Demand")
plt.xlabel("Week")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "01_weekly_demand_trend.png")
plt.close()


# --------------------------------------------------
# 6. FEATURE ENGINEERING
# --------------------------------------------------

model_df = weekly_df.copy()
model_df = model_df.set_index("week")

# Previous week's demand
model_df["lag_1"] = model_df["demand"].shift(1)

# Demand from two weeks earlier
model_df["lag_2"] = model_df["demand"].shift(2)

# Average demand from the previous four weeks
# shift(1) prevents the current target from leaking
# into its own feature.
model_df["rolling_mean_4"] = (
    model_df["demand"]
    .shift(1)
    .rolling(window=4)
    .mean()
)

# Calendar features
model_df["week_number"] = (
    model_df.index.isocalendar().week.astype(int)
)

model_df["month"] = model_df.index.month

model_df = model_df.dropna()

features = [
    "lag_1",
    "lag_2",
    "rolling_mean_4",
    "week_number",
    "month"
]

X = model_df[features]
y = model_df["demand"]

print("\nFeatures used:")
print(features)

print("Model dataset shape:", model_df.shape)


# --------------------------------------------------
# 7. CHRONOLOGICAL TRAIN-TEST SPLIT
# --------------------------------------------------

# Do not randomly shuffle time-series data.
# Train on earlier weeks and test on later weeks.

split_index = int(len(model_df) * 0.80)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("\nTraining observations:", len(X_train))
print("Testing observations:", len(X_test))


# --------------------------------------------------
# 8. BASELINE FORECAST
# --------------------------------------------------

# Baseline: predict that next week's demand
# will equal the previous week's demand.

baseline_predictions = X_test["lag_1"].values


# --------------------------------------------------
# 9. TRAIN RANDOM FOREST MODEL
# --------------------------------------------------

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=6,
    min_samples_split=4,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

# Demand cannot be negative.
predictions = np.maximum(predictions, 0)


# --------------------------------------------------
# 10. EVALUATE MODEL PERFORMANCE
# --------------------------------------------------

def calculate_metrics(actual, predicted):
    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    r2 = r2_score(actual, predicted)

    return {
        "MAE": float(mae),
        "RMSE": float(rmse),
        "R2": float(r2)
    }


model_metrics = calculate_metrics(y_test, predictions)

baseline_metrics = calculate_metrics(
    y_test,
    baseline_predictions
)

print("\nRandom Forest performance:")
print(model_metrics)

print("\nBaseline performance:")
print(baseline_metrics)

all_metrics = {
    "random_forest": model_metrics,
    "previous_week_baseline": baseline_metrics
}

with open(
    RESULTS_DIR / "model_metrics.json",
    "w"
) as file:
    json.dump(all_metrics, file, indent=4)


# --------------------------------------------------
# 11. SAVE ACTUAL VS PREDICTED VALUES
# --------------------------------------------------

comparison = pd.DataFrame({
    "week": y_test.index,
    "actual_demand": y_test.values,
    "predicted_demand": predictions,
    "baseline_prediction": baseline_predictions
})

comparison.to_csv(
    RESULTS_DIR / "actual_vs_predicted.csv",
    index=False
)


# --------------------------------------------------
# 12. ACTUAL VS PREDICTED GRAPH
# --------------------------------------------------

plt.figure(figsize=(12, 5))

plt.plot(
    comparison["week"],
    comparison["actual_demand"],
    marker="o",
    label="Actual Demand"
)

plt.plot(
    comparison["week"],
    comparison["predicted_demand"],
    marker="o",
    label="Random Forest Prediction"
)

plt.title("Actual vs Predicted Weekly Demand")
plt.xlabel("Week")
plt.ylabel("Number of Orders")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "02_actual_vs_predicted.png"
)

plt.close()


# --------------------------------------------------
# 13. FEATURE IMPORTANCE GRAPH
# --------------------------------------------------

importance = pd.DataFrame({
    "feature": features,
    "importance": model.feature_importances_
}).sort_values(
    by="importance",
    ascending=False
)

importance.to_csv(
    RESULTS_DIR / "feature_importance.csv",
    index=False
)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=importance,
    x="importance",
    y="feature"
)

plt.title("Random Forest Feature Importance")
plt.xlabel("Importance")
plt.ylabel("Feature")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "03_feature_importance.png"
)

plt.close()


# --------------------------------------------------
# 14. FORECAST THE NEXT FOUR WEEKS
# --------------------------------------------------

history = weekly_demand.copy()
future_rows = []

for _ in range(4):

    next_week = history.index[-1] + pd.Timedelta(days=7)

    lag_1 = float(history.iloc[-1])
    lag_2 = float(history.iloc[-2])
    rolling_mean_4 = float(history.iloc[-4:].mean())

    week_number = int(next_week.isocalendar().week)
    month = int(next_week.month)

    future_features = pd.DataFrame([{
        "lag_1": lag_1,
        "lag_2": lag_2,
        "rolling_mean_4": rolling_mean_4,
        "week_number": week_number,
        "month": month
    }])

    future_prediction = float(
        model.predict(future_features[features])[0]
    )

    future_prediction = max(0, future_prediction)

    # Round predicted order count to a whole number.
    future_prediction = round(future_prediction)

    future_rows.append({
        "week": next_week,
        "forecasted_demand": future_prediction
    })

    # Add prediction to history for recursive forecasting.
    history.loc[next_week] = future_prediction


future_df = pd.DataFrame(future_rows)

future_df.to_csv(
    RESULTS_DIR / "next_four_weeks_forecast.csv",
    index=False
)

print("\nNext four weeks forecast:")
print(future_df)


# --------------------------------------------------
# 15. FUTURE FORECAST GRAPH
# --------------------------------------------------

plt.figure(figsize=(12, 5))

plt.plot(
    weekly_demand.index,
    weekly_demand.values,
    label="Historical Demand"
)

plt.plot(
    future_df["week"],
    future_df["forecasted_demand"],
    marker="o",
    linestyle="--",
    label="Future Forecast"
)

plt.title("Four-Week Logistics Demand Forecast")
plt.xlabel("Week")
plt.ylabel("Number of Orders")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "04_future_demand_forecast.png"
)

plt.close()


# --------------------------------------------------
# 16. FINISH
# --------------------------------------------------

print("\nProject execution completed successfully.")
print("Results saved in:", RESULTS_DIR)
print("Charts saved in:", CHARTS_DIR)

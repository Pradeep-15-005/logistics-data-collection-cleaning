
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data" / "validated_logistics_orders.csv"
RESULTS_DIR = BASE_DIR / "results"
VIS_DIR = BASE_DIR / "visualizations"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
VIS_DIR.mkdir(parents=True, exist_ok=True)


def run_forecasting():

    df = pd.read_csv(INPUT_FILE)

    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"],
        errors="coerce"
    )

    df = df.dropna(
        subset=["order_purchase_timestamp"]
    )

    weekly = (
        df.set_index("order_purchase_timestamp")
        .resample("W-MON")["order_id"]
        .count()
        .rename("demand")
        .to_frame()
    )

    weekly["lag_1"] = weekly["demand"].shift(1)
    weekly["lag_2"] = weekly["demand"].shift(2)

    weekly["rolling_mean_4"] = (
        weekly["demand"].shift(1)
        .rolling(4)
        .mean()
    )

    weekly["month"] = weekly.index.month
    weekly["week_number"] = weekly.index.isocalendar().week.astype(int)

    model_data = weekly.dropna().copy()

    if len(model_data) < 20:
        raise ValueError(
            "Not enough weekly observations for this model."
        )

    features = [
        "lag_1",
        "lag_2",
        "rolling_mean_4",
        "month",
        "week_number"
    ]

    X = model_data[features]
    y = model_data["demand"]

    split = int(len(model_data) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        max_depth=5
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(
        y_test, predictions
    ) ** 0.5

    r2 = r2_score(y_test, predictions)

    comparison = pd.DataFrame({
        "Actual Demand": y_test.values,
        "Predicted Demand": predictions
    }, index=y_test.index)

    comparison.to_csv(
        RESULTS_DIR / "forecast_comparison.csv"
    )

    metrics = pd.DataFrame({
        "Metric": ["MAE", "RMSE", "R2"],
        "Value": [mae, rmse, r2]
    })

    metrics.to_csv(
        RESULTS_DIR / "forecast_metrics.csv",
        index=False
    )

    plt.figure(figsize=(11, 5))
    plt.plot(
        comparison.index,
        comparison["Actual Demand"],
        label="Actual"
    )
    plt.plot(
        comparison.index,
        comparison["Predicted Demand"],
        label="Predicted"
    )

    plt.title("Weekly Demand: Actual vs Predicted")
    plt.xlabel("Week")
    plt.ylabel("Number of Orders")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        VIS_DIR / "06_demand_forecast.png",
        dpi=300
    )

    plt.close()

    print("\nFORECASTING COMPLETED")
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))
    print("R2:", round(r2, 3))

    return model, comparison


if __name__ == "__main__":
    run_forecasting()

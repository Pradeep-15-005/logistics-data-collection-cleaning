
from src.data_preparation import prepare_data
from src.eda import run_eda
from src.forecasting import run_forecasting
from src.optimization import run_optimization
from src.simulation import run_simulation


def main():

    print("\n================================")
    print("WEEK 6 INTEGRATED LOGISTICS PROJECT")
    print("================================")

    print("\nSTEP 1: DATA PREPARATION")
    prepare_data()

    print("\nSTEP 2: EXPLORATORY DATA ANALYSIS")
    run_eda()

    print("\nSTEP 3: DEMAND FORECASTING")
    run_forecasting()

    print("\nSTEP 4: SUPPLY CHAIN OPTIMIZATION")
    run_optimization()

    print("\nSTEP 5: SCENARIO SIMULATION")
    run_simulation()

    print("\n================================")
    print("WEEK 6 PROJECT COMPLETED")
    print("================================")


if __name__ == "__main__":
    main()

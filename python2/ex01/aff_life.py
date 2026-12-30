import matplotlib.pyplot as plt
import pandas as pd

from load_csv import load


def plot_life_expectancy(dataset: pd.DataFrame, country: str):
    """Plot the life expectancy of a country over the years"""
    rows = dataset[dataset["country"] == country]
    if rows.empty:
        raise ValueError(f"{country} is not in the data set")
    values = rows.iloc[0].drop("country")
    years = values.index.astype(int).to_numpy()
    plt.plot(years, values.astype(float).to_numpy())
    plt.title(f"{country} Life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.xticks(range(1800, 2081, 40))
    plt.show()


def main():
    """Load the data and display the plot"""
    try:
        dataset = load("life_expectancy_years.csv")
        if dataset is None:
            return
        plot_life_expectancy(dataset, "Lebanon")
    except (KeyError, TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()

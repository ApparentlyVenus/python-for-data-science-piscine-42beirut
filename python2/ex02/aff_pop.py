import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

from load_csv import load


def to_number(value: str) -> float:
    """Convert a population such as '3.28M' or '410k' to a number."""
    text = str(value).strip()
    multipliers = {"k": 1e3, "M": 1e6, "B": 1e9}
    if text and text[-1] in multipliers:
        return float(text[:-1]) * multipliers[text[-1]]
    return float(text)


def get_population(dataset: pd.DataFrame, country: str) -> pd.Series:
    """Return the population of a country from 1800 to 2050."""
    rows = dataset[dataset["country"] == country]
    if rows.empty:
        raise ValueError(f"{country} is not in the data set")
    values = rows.iloc[0].loc["1800":"2050"].map(to_number)
    values.index = values.index.astype(int)
    return values


def plot_population(dataset: pd.DataFrame, countries: list):
    """Plot the population of each country on the same graph."""
    for country in countries:
        values = get_population(dataset, country)
        years = values.index.to_numpy()
        plt.plot(years, values.to_numpy(dtype=float), label=country)
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.gca().yaxis.set_major_formatter(
        FuncFormatter(lambda number, _: f"{number / 1e6:g}M")
    )
    plt.legend(loc="lower right")
    plt.show()


def main():
    """Load the data set and compare two countries."""
    try:
        dataset = load("population_total.csv")
        if dataset is None:
            return
        plot_population(dataset, ["Lebanon", "Jordan"])
    except (KeyError, TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()

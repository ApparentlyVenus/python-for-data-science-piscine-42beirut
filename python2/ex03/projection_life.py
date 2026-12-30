import matplotlib.pyplot as plt
import pandas as pd

from load_csv import load


def to_number(value: str) -> float:
    """Convert a value such as '1.5k' or '1900' to a number."""
    text = str(value).strip()
    multipliers = {"k": 1e3, "M": 1e6, "B": 1e9}
    if text and text[-1] in multipliers:
        return float(text[:-1]) * multipliers[text[-1]]
    return float(text)


def merge_year(income: pd.DataFrame, life: pd.DataFrame,
               year: str) -> pd.DataFrame:
    """Return the income and life expectancy of each country for a year."""
    merged = pd.merge(
        income[["country", year]],
        life[["country", year]],
        on="country",
        suffixes=("_income", "_life"),
    ).dropna()
    merged[f"{year}_income"] = merged[f"{year}_income"].map(to_number)
    return merged


def plot_projection(merged: pd.DataFrame, year: str):
    """Plot life expectancy against income, one point per country."""
    plt.scatter(
        merged[f"{year}_income"].to_numpy(dtype=float),
        merged[f"{year}_life"].to_numpy(dtype=float),
        label="Countries",
    )
    plt.title(year)
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life expectancy")
    plt.xscale("log")
    plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
    plt.legend()
    plt.show()


def main():
    """Load both data sets and display the projection."""
    try:
        income = load("income_per_person_gdppercapita_ppp_"
                      "inflation_adjusted.csv")
        life = load("life_expectancy_years.csv")
        if income is None or life is None:
            return
        plot_projection(merge_year(income, life, "1900"), "1900")
    except (KeyError, TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
    except KeyboardInterrupt:
        print("\nInterrupted")


if __name__ == "__main__":
    main()

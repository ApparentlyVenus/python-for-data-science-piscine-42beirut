from typing import Any


def mean(values: list) -> float:
    """Return average of the values"""
    return sum(values) / len(values)


def percentile(values: list, fraction: float) -> float:
    """Return the value at a fraction of the sorted list"""
    position = (len(values) - 1) * fraction
    low = int(position)
    high = min(low + 1, len(values) - 1)
    return values[low] + (values[high] - values[low]) * (position - low)


def median(values: list) -> float:
    """Return the midle of the sorted values"""
    middle = len(values) // 2
    if len(values) % 2:
        return values[middle]
    return (values[middle - 1] + values[middle]) / 2


def quartile(values: list) -> list:
    """Return the 25% and the 75% of the sorted list"""
    return [float(percentile(values, 0.25)), float(percentile(values, 0.75))]


def variance(values: list) -> float:
    """Return the variance of the values"""
    average = mean(values)
    return sum((value - average) ** 2 for value in values) / len(values)


def std(values: list) -> float:
    """Return the standard deviatin of the values"""
    return variance(values) ** 0.5


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Print each statistic asked in kwargs for the numbers in args."""
    operations = {
        "mean": mean,
        "median": median,
        "quartile": quartile,
        "std": std,
        "var": variance,
    }
    for name in kwargs.values():
        try:
            if name not in operations:
                continue
            if not args:
                raise ValueError("no values")
            if not all(isinstance(value, (int, float)) for value in args):
                raise TypeError("values must be numbers")
            print(f"{name} : {operations[name](sorted(args))}")
        except (TypeError, ValueError, OverflowError):
            print("ERROR")

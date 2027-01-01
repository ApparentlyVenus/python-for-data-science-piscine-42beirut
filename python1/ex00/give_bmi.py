import numpy as np


def check_numbers(values: list, name: str) -> np.ndarray:
    """Return values as an array, or raise if not a list of numbers."""
    if not isinstance(values, list):
        raise TypeError(f"{name} must be a list")
    if not all(type(value) in (int, float) for value in values):
        raise TypeError(f"{name} must contain only int or float")
    return np.array(values)


def give_bmi(
    height: list[int | float], weight: list[int | float]
) -> list[int | float]:
    """Return the BMI of each height (m) and weight (kg) pair."""
    try:
        heights = check_numbers(height, "height")
        weights = check_numbers(weight, "weight")
        if len(heights) != len(weights):
            raise ValueError("height and weight must have the same size")
        if np.any(heights <= 0) or np.any(weights <= 0):
            raise ValueError("height and weight must be positive")
        return (weights / heights ** 2).tolist()
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return True for each BMI above the limit, False otherwise."""
    try:
        values = check_numbers(bmi, "bmi")
        if type(limit) is not int:
            raise TypeError("limit must be an int")
        return (values > limit).tolist()
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return []

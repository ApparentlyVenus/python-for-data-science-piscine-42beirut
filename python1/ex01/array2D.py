import numpy as np


def check_numbers(family: list) -> np.ndarray:
    """Return family as an array, or raise if not a 2D list of numbers."""
    if not isinstance(family, list):
        raise TypeError("family must be a list")
    if not all(isinstance(row, list) for row in family):
        raise TypeError("family must be a 2D list")
    if len({len(row) for row in family}) != 1:
        raise ValueError("family must have rows, all of the same size")
    array = np.array(family)
    if array.ndim != 2:
        raise ValueError("family must be a 2D list")
    if array.dtype.kind not in "if":
        raise TypeError("family must contain only int or float")
    return array


def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D list and return the rows from start to end."""
    try:
        if type(start) is not int or type(end) is not int:
            raise TypeError("start and end must be int")
        array = check_numbers(family)
        print(f"My shape is : {array.shape}")
        sliced = array[start:end]
        print(f"My new shape is : {sliced.shape}")
        return sliced.tolist()
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
        return []

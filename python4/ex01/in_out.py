def square(x: int | float) -> int | float:
    """Return the value squared"""
    return x * x


def pow(x: int | float) -> int | float:
    """Return the value to the power of itself"""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a function that applies function to x again at each call"""
    count = 0

    def inner() -> float:
        """Apply function to the last result and return it"""
        nonlocal x, count
        count += 1
        x = function(x)
        return x
    return inner

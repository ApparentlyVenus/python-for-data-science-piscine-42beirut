from typing import Any


def callLimit(limit: int):
    """Return a decorator allowing a function to run limit times"""
    count = 0

    def callLimiter(function):
        """Wrap function with the call limit"""
        def limit_function(*args: Any, **kwds: Any):
            """Call function, or print an error past the limit"""
            nonlocal count
            if (count < limit):
                count += 1
                return function(*args, **kwds)
            print(f"Error: {function} call too many times")
        return limit_function
    return callLimiter

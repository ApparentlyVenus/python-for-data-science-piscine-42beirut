from sys import argv
from ft_filter import ft_filter


def parse_arguments(arguments: list) -> tuple:
    """Parse and return arguments."""
    if len(arguments) != 3:
        raise AssertionError("the arguments are bad")
    try:
        n = int(arguments[2])
    except ValueError:
        raise AssertionError("the arguments are bad")
    return arguments[1], n


def main():
    """Print the words of S that are longer than N characters."""
    try:
        s, n = parse_arguments(argv)
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return
    result = [string for string in ft_filter(lambda m: len(m) > n, s.split())]
    print(result)


if __name__ == "__main__":
    main()

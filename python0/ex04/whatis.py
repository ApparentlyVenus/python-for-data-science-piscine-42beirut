from sys import argv


def parse_argument() -> int:
    """Parse the argument."""
    if (len(argv) != 2):
        raise AssertionError("AssertionError: more than one argument provided")
    try:
        arg = int(argv[1])
        return arg
    except ValueError:
        raise AssertionError("AssertionError: argument is not an integer")


try:
    arg = parse_argument()
    if (arg % 2 == 0):
        print("I'm Even!")
    else:
        print("I'm Odd!")
except AssertionError as e:
    print(e)

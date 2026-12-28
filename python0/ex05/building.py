from sys import argv, exit, stdin
from string import punctuation


def parse_argument() -> str:
    """Parse and return the text argument."""
    if len(argv) > 2:
        raise AssertionError("more than one argument provided")
    if len(argv) < 2:
        try:
            print("What is the text to count?")
            return stdin.readline()
        except (KeyboardInterrupt, OSError):
            exit(1)
    return argv[1]


def main():
    """Count and display character types in a string argument."""
    try:
        text = parse_argument()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        exit(1)

    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    digits = sum(1 for c in text if c.isdigit())
    spaces = sum(1 for c in text if c.isspace())
    punct = sum(1 for c in text if c in punctuation)

    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punct} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


if __name__ == "__main__":
    main()
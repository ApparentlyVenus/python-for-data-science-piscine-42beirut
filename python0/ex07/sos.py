from sys import argv, exit


def _morse():
    """Return the Morse code dictionary."""
    return {
        " ": "/ ", "A": ".- ", "B": "-... ", "C": "-.-. ", "D": "-.. ",
        "E": ". ", "F": "..-. ", "G": "--. ", "H": ".... ",
        "I": ".. ", "J": ".--- ", "K": "-.- ", "L": ".-.. ",
        "M": "-- ", "N": "-. ", "O": "--- ", "P": ".--. ",
        "Q": "--.- ", "R": ".-. ", "S": "... ", "T": "- ",
        "U": "..- ", "V": "...- ", "W": ".-- ", "X": "-..- ",
        "Y": "-.-- ", "Z": "--.. ",
        "0": "----- ", "1": ".---- ", "2": "..--- ", "3": "...-- ",
        "4": "....- ", "5": "..... ", "6": "-.... ", "7": "--... ",
        "8": "---.. ", "9": "----. ",
    }


def encode(text):
    """Encode text into Morse code."""
    morse = _morse()
    return "".join(morse[c] for c in text.upper()).rstrip()


def parse_argument() -> str:
    """Parse and return the text argument."""
    if len(argv) != 2:
        raise AssertionError("the arguments are bad")
    text = argv[1]
    morse = _morse()
    for c in text:
        if c.upper() not in morse:
            raise AssertionError("the argument is not valid")
    return text


def main():
    """Encode a string argument into Morse code."""
    try:
        text = parse_argument()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        exit(1)
    print(encode(text))


if __name__ == "__main__":
    main()

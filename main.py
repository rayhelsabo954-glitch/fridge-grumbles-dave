"""What the Fridge Grumbles at 2 AM - one-line entry.

Prints a single complaint from a refrigerator at 2 AM,
at most 139 characters, as the bounty requires.
"""

LINE = (
    "It's 2 AM, Dave: you didn't open me for food, you opened me to check "
    "whether your life choices had improved. They haven't. Close the door."
)


def check(line: str) -> str:
    """Return the line unchanged if it fits the bounty format."""
    if len(line) > 139:
        raise ValueError(f"line is {len(line)} characters, over the 139 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    return line


def main() -> None:
    print(check(LINE))


if __name__ == "__main__":
    main()

# Program Name: Sprint2_CoinConverter.py
# Course: IT3883/Section W01
# Student Name: Nelson Woghiren
# Assignment Number: Final Exam - Sprint 2
# Due Date: 7/27/2026
# Purpose: This program reads a pseudo-English statement describing an
# amount of money in coins and converts it into a dollar amount. It also
# includes improved input validation and error handling.
# Resources Used: Class notes, textbook, and prior knowledge

COIN_VALUES = {
    "penny": 1,
    "pennies": 1,
    "nickel": 5,
    "nickels": 5,
    "dime": 10,
    "dimes": 10,
    "quarter": 25,
    "quarters": 25
}


def convert_coins(sentence):
    total_cents = 0

    # Make the input lowercase and remove extra spaces
    sentence = " ".join(sentence.lower().split())

    # Separate each quantity and denomination pair
    coin_groups = sentence.split(" and ")

    for group in coin_groups:
        parts = group.split()

        if len(parts) != 2:
            raise ValueError(
                f"Invalid coin statement: '{group}'"
            )

        try:
            quantity = int(parts[0])
        except ValueError:
            raise ValueError(
                f"Invalid quantity: '{parts[0]}'"
            )

        if quantity < 0:
            raise ValueError(
                "Coin quantities cannot be negative."
            )

        denomination = parts[1]

        if denomination not in COIN_VALUES:
            raise ValueError(
                f"Unknown coin denomination: '{denomination}'"
            )

        total_cents += quantity * COIN_VALUES[denomination]

    return total_cents / 100


def main():
    print("Coin Statement Converter")
    print("Example: 4 dimes and 7 quarters")

    sentence = input("Enter a coin statement: ")

    try:
        dollar_amount = convert_coins(sentence)
        print(f"{dollar_amount:.2f}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
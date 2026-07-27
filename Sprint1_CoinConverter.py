# Program Name: Sprint1_CoinConverter.py
# Course: IT3883/Section W01
# Student Name: Nelson Woghiren
# Assignment Number: Final Exam - Sprint 1
# Due Date: 7/27/2026
# Purpose: This program reads a pseudo-English statement describing an
# amount of money in coins and converts it into a dollar amount.
# Resources Used: Class notes, textbook, and prior knowledge

COIN_VALUES = {
    "penny": 0.01,
    "pennies": 0.01,
    "nickel": 0.05,
    "nickels": 0.05,
    "dime": 0.10,
    "dimes": 0.10,
    "quarter": 0.25,
    "quarters": 0.25
}


def convert_coins(sentence):
    total = 0.0

    # Separate each quantity and denomination pair
    coin_groups = sentence.split(" and ")

    for group in coin_groups:
        parts = group.split()

        quantity = int(parts[0])
        denomination = parts[1]

        total += quantity * COIN_VALUES[denomination]

    return total


def main():
    sentence = input("Enter a coin statement: ")

    dollar_amount = convert_coins(sentence)

    print(f"{dollar_amount:.2f}")


if __name__ == "__main__":
    main()
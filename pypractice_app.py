from pathlib import Path, PurePath
import json


def main():
    def calculate_discount(price, discount):
        try:
            discounted = float(price) * float(discount/100)
            return float(price) - discounted
        except ValueError:
            print("Must enter a integer")


    print(calculate_discount(100, 10))


main()

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Read number safely
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Main menu
def main():
    while True:
        print("\n===== CALCULATOR MENU =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Conversion")
        print("6. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", add(a, b))

        elif choice == "2":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", subtract(a, b))

        elif choice == "3":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", multiply(a, b))

        elif choice == "4":
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", divide(a, b))

        elif choice == "5":
            print("\n===== UNIT CONVERSION =====")
            print("1. Kilometres to Miles")
            print("2. Celsius to Fahrenheit")
            print("3. Kilograms to Pounds")
            print("4. Back to Main Menu")

            unit_choice = input("Choose conversion: ").strip()

            if unit_choice == "1":
                km = read_number("Enter kilometres: ")
                print("Miles:", km_to_miles(km))

            elif unit_choice == "2":
                c = read_number("Enter Celsius: ")
                print("Fahrenheit:", celsius_to_fahrenheit(c))

            elif unit_choice == "3":
                kg = read_number("Enter kilograms: ")
                print("Pounds:", kg_to_pounds(kg))

            elif unit_choice == "4":
                continue

            else:
                print("Invalid conversion choice!")

        elif choice == "6":
            print("Thank you! Goodbye.")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Start the program
if __name__ == "__main__":
    main()


from calculator import operations


def display_menu():
    print("\n========== PYTHON CALCULATOR ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Square Root")
    print("8. Exit")
    print("=======================================")


def get_number(message):
    return float(input(message))


def run_calculator():

    while True:
        display_menu()

        choice = input("Enter your choice (1-8): ")

        if choice == "8":
            print("Thank you for using Python Calculator!")
            break

        try:
            if choice == "7":
                number = get_number("Enter a number: ")
                result = operations.square_root(number)

            elif choice in ["1", "2", "3", "4", "5", "6"]:

                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")

                if choice == "1":
                    result = operations.add(a, b)

                elif choice == "2":
                    result = operations.subtract(a, b)

                elif choice == "3":
                    result = operations.multiply(a, b)

                elif choice == "4":
                    result = operations.divide(a, b)

                elif choice == "5":
                    result = operations.modulus(a, b)

                elif choice == "6":
                    result = operations.power(a, b)

            else:
                print("Invalid choice. Please select 1-8.")
                continue

            print("Result:", result)

        except ValueError as error:
            print("Error:", error)

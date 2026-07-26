import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b


def square_root(a):
    if a < 0:
        return "Error: Square root of a negative number is not a real number."
    return math.sqrt(a)


def calculator():
    while True:
        print("\n===== CALCULATOR CLI APP =====")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Square Root (√)")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "6":
            print("Thank you for using the calculator!")
            break

        if choice not in ("1", "2", "3", "4", "5"):
            print("Invalid choice. Please select 1-6.")
            continue

        try:
            if choice == "5":
                num = float(input("Enter a number: "))
                result = square_root(num)

                if isinstance(result, str):
                    print(result)
                else:
                    print(f"Result: √{num:g} = {result:g}")
                continue

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        if choice == "1":
            result = add(num1, num2)
            operator = "+"
        elif choice == "2":
            result = subtract(num1, num2)
            operator = "-"
        elif choice == "3":
            result = multiply(num1, num2)
            operator = "*"
        else:
            result = divide(num1, num2)
            operator = "/"

        if isinstance(result, str):
            print(result)
        else:
            print(f"Result: {num1:g} {operator} {num2:g} = {result:g}")


if __name__ == "__main__":
    calculator()

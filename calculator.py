def add(a: float, b: float) -> float:
    return a + b
def subtract(a: float, b: float) -> float:
    return a - b
def multiply(a: float, b: float) -> float:
    return a * b
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
OPERATIONS = {
    "1": ("+", add),
    "2": ("-", subtract),
    "3": ("*", multiply),
    "4": ("/", divide),
}
def show_menu() -> None:
    """Print the menu of available operations."""
    print("\nCALCULATOR")
    print("1. Addition        (+)")
    print("2. Subtraction     (-)")
    print("3. Multiplication  (*)")
    print("4. Division        (/)")
    print("5. Exit")
def get_number(prompt: str) -> float:
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
def format_result(value: float) -> str:
    return str(int(value)) if value == int(value) else str(round(value, 10))
def main() -> None:
    print("Welcome to the Calculator CLI!")
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice not in OPERATIONS:
            print("Invalid choice. Please select 1-5.")
            continue
        symbol, operation = OPERATIONS[choice]
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        try:
            result = operation(a, b)
            print(f"\nResult: {format_result(a)} {symbol} {format_result(b)} = {format_result(result)}")
        except ZeroDivisionError as err:
            print(f"\nError: {err}")
        again = input("\nDo another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break
if __name__ == "__main__":
    main()

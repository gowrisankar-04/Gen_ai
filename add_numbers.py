"""Simple addition script."""


def add_numbers(a, b):
    """Return the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    try:
        x = float(input("Enter the first number: "))
        y = float(input("Enter the second number: "))
        print(f"Sum: {add_numbers(x, y)}")
    except ValueError:
        print("Please enter valid numeric values.")

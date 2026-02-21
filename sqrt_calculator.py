import math


def calculate_square_root():
    while True:
        user_input = input("Enter an integer (or 'q' to quit): ").strip()

        if user_input.lower() == 'q':
            print("Goodbye!")
            break

        try:
            number = int(user_input)
        except ValueError:
            print(f"Error: '{user_input}' is not a valid integer. Please try again.\n")
            continue

        if number < 0:
            print(f"Error: Cannot compute the square root of a negative number ({number}).\n")
            continue

        result = math.sqrt(number)

        if result == int(result):
            print(f"sqrt({number}) = {int(result)}\n")
        else:
            print(f"sqrt({number}) = {result:.6f}\n")


if __name__ == "__main__":
    print("=== Square Root Calculator ===\n")
    calculate_square_root()

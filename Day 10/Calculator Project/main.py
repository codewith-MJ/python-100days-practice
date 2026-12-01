from art import logo

def add(n1, n2):
    return n1 + n2

# TODO: Write out the other 3 functions - subtract, multiply and divide.
def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

# TODO: Add these 4 functions into a dictionary as the values. Keys = "+", "-", "*", "/"
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    print(logo)
    should_accumulate = True
    first_number = float(input("What's the first number?"))

    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Pick an operation: ")
        next_number = float(input("What's the next number?"))
        result = operations[operation_symbol](first_number, next_number)
        print(f"{first_number} {operation_symbol} {next_number} = {result}")

        choice = input(f"Type 'y' ro continue calculation with {result}, or type 'n' to start a new calculation: ").lower()

        if choice == "y":
            first_number = result
        else:
            continue_calculating = False
            print("\n" * 20)
            calculator()

calculator()

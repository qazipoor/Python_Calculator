# Importing ASCII art for logo
import art

# Creating addition, subtraction, multiplication and division functions
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

# Storing a reference for each above functions to a dictionary
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

# Calculator function
def calculator(calculated_number):
    # Printing logo at the beginning of each calculation iteration
    print(art.logo)

    # Printing Math operations at the beginning of each calculation iteration
    for symbol in operations:
        print(symbol)

    # Set the first number to user input if the user decided to use a new first number or set that to calculated number if the user decided to use the calculated number
    if calculated_number == 0:
        first_number = float(input("Please enter the first number... \n"))
    else:
        first_number = calculated_number

    # Ask the user to choose a math operator
    mathematical_operator = input("Please enter the Mathematical Operator... \n")
    # Ask the user to enter a number as the second number
    second_number = float(input("Please enter the second number... \n"))
    # Calculating
    result = operations[mathematical_operator](first_number, second_number)
    # Outputting the calculation result
    print(f"{first_number} {mathematical_operator} {second_number} = {result}")

    # Asking the user if s/he wants to continue with calculated number or start with a new first number
    continue_with_previous_result = input(
        f"Do you want to continue working with the previous result? type y to use {result} as the fist number or type n to set a new first number. \n").lower()

    if continue_with_previous_result == "y":
        calculator(result)
    else:
        calculator(0)

calculator(0)
'''
A simple Calculator App
only providing simple operations with 2 numbers. The user can choose how many calculations they want to do.
The user can choose between +, -, *, / and ~ (Remainder).
No Validation if input is correct, so if the user enters something wrong, the program will crash. This is intentional, because it is a simple calculator and not a robust application.
'''

def get_operator(text: str)-> str:
    '''
    Gets the operator from the input string. Checks if it is valid and returns it.
    '''
    operators = ["+", "-", "*", "/", "~"]
    for operator in operators:
        if operator in text:
            return operator
    return ""   # If no operator is found, return an empty string.
                # This can be used to check if the input is valid.


def split_input(text: str, operator: str) -> list:
    '''
    Splits the input string into 3 parts: number1, operator, number2.
    :return: list -> a list [number1, operator, number2].
    '''
    parts = text.split(operator)
    if len(parts) != 2:
        raise ValueError("Invalid input. Please enter a valid calculation.")
    return [parts[0].strip(), operator, parts[1].strip()]


def calculate(text_input: str):
    '''
    Calculates the result of a inputstring.
    Depending on the Orperation different cases are done.
    Because of Remainder an own function is written.
    '''
    parts = []
    operator = get_operator(text_input)
    if operator != "":
        parts = split_input(text_input, operator)

    match operator:
        case "+": print_result(int(parts[0]) + int(parts[2]))
        case "-": print_result(int(parts[0]) - int(parts[2]))
        case "*": print_result(int(parts[0]) * int(parts[2]))
        case "/": print_result(int(int(parts[0]) / int(parts[2])))
        case "~": print_result(int(parts[0]) // int(parts[2]),
                                int(parts[0]) % int(parts[2]))
        # default case added to handle invalid input.
        case _ : print(f"Invalid Input {text_input}. Please enter a valid calculation.")


def print_result(result: int, remainder: int|str = None):
    '''
    Prints the result of the calculation. Eg.: 1 Parameter, if remainder 2 Parameters
    Replaces the "print(f'... in main)
    '''
    print(f"The answer is {result}")
    if remainder is not None:
        print(f"The remainder is {remainder}")


print("Welcome to the Python calculator!")
calcs: int  = int(input("How many calculations do you want to do? "))
for _ in range(calcs):
    user_input: str = input("What do you want to calculate? ")
    calculate(user_input)

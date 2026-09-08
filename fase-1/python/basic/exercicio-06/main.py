def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_int_input(prompt):
    while True:

        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
continue_calculation = 'yes'

while continue_calculation == 'yes':

    num1 = get_float_input("Enter the first number: ")
    num2 = get_float_input("Enter the second number: ")



    print("1 - Addition")
    print("2 - Subtraction")
    print("3 - Multiplication")
    print("4 - Division")
    while True:
        operation = get_int_input("Select operation (1/2/3/4): ")
        if operation not in [1, 2, 3, 4]:
            print("Invalid operation. Please select a valid operation.")
            continue
        else:
            break
    match operation:
        case 1:
            result = num1 + num2
            print(f"The result of addition is: {result}")
        case 2:
            result = num1 - num2
            print(f"The result of subtraction is: {result}")
        case 3:
            result = num1 * num2
            print(f"The result of multiplication is: {result}")
        case 4:
            if num2 != 0:
                result = num1 / num2
                print(f"The result of division is: {result}")
            else:
                print("Error: Division by zero is not allowed.")

    while True:
        continue_calculation = input("Do you want to perform another calculation? (yes/no): ").strip().lower()

        if continue_calculation not in ["yes", "no"]:
            print("Invalid input. Please enter 'yes' or 'no'.")
        elif continue_calculation == "yes":
            break
        else:
            print("Thank you for using the calculator. Goodbye!")
            break

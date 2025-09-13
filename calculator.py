print("Welcome to my Calculator Project!")

invalid_input = True
while invalid_input:
    try:
        first_num = int(input("Please enter the first number: "))
        second_num = int(input("Please enter the second number: "))
        invalid_input = False
    except:
        print("Error occurred. Please enter a valid number.")
    
operation = input("Please choose the operation you would like: +, -, /, *: ")
match operation:
    case '*':
        print(f"Your answer is: {first_num * second_num}")
    case '+':
        print(f"Your answer is: {first_num + second_num}")
    case '-':
        print(f"Your answer is: {first_num - second_num}")
    case '/':
        try:
            print(f"Your answer is: {first_num / second_num}")
        except ZeroDivisionError:
            print("Cannot divide by 0")
    case _:
        print("Error occured. Please enter a valid operation.")

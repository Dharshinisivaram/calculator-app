def do_addition(a, b):
    print("Result:", a + b)

def do_subtraction(a, b):
    print("Result:", a - b)

def do_multiplication(a, b):
    print("Result:", a * b)

def area_of_rectangle(length,width):
    return length * width


def main():
    print("Welcome to the Calculator App!")
    print("Select the function from given options:")
    print("1. Add")
    print("2. Subtract")
    print("3. multiply")
    print("4.calculate area of rectangle:")

    input_choice = input("Please enter your choice (1 or 2 or 3): ")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if input_choice == '1':
        do_addition(a, b)
    elif input_choice == '2':
        do_subtraction(a, b)
    elif input_choice == '3':
        do_multiplication(a, b)
    elif input_choice =="4":
        length = a 
        width = b
        result = area_of_rectangle(length, width)
    else:
        print("Invalid choice")
        return

if __name__ == "__main__":
    main()


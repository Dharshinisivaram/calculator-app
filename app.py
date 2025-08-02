def do_addition(a, b):
    print("Result:", a + b)

def do_subtraction(a, b):
    print("Result:", a - b)

def main():
    print("Welcome to the Calculator App!")
    print("Select the function from given options:")
    print("1. Add")
    print("2. Subtract")

    input_choice = input("Please enter your choice (1 or 2): ")

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if input_choice == '1':
        do_addition(a, b)
    elif input_choice == '2':
        do_subtraction(a, b)
    else:
        print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()


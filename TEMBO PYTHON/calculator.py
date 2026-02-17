# Calculator Program

def add(a, b):
    """Performs addition"""
    return a + b

def subtract(a, b):
    """Performs subtraction"""
    return a - b

def multiply(a, b):
    """Performs multiplication"""
    return a * b

def divide(a, b):
    """Performs division"""
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b

def get_number(prompt):
    """Gets a number from the user with error handling"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def display_menu():
    """Displays the calculator menu"""
    print("\n===== CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

def main():
    """Main calculator function"""
    while True:
        display_menu()
        
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '5':
            print("Thank you for using the calculator. Goodbye!")
            break
        
        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice! Please select 1-5.")
            continue
        
        # Get numbers from user
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        
        # Perform calculation based on choice
        if choice == '1':
            result = add(num1, num2)
            operation = "+"
        elif choice == '2':
            result = subtract(num1, num2)
            operation = "-"
        elif choice == '3':
            result = multiply(num1, num2)
            operation = "*"
        elif choice == '4':
            result = divide(num1, num2)
            operation = "/"
        
        # Display result
        if isinstance(result, str):  # Error message
            print(f"\nResult: {result}")
        else:
            print(f"\n{num1} {operation} {num2} = {result}")

# Run the calculator
if __name__ == "__main__":
    main()


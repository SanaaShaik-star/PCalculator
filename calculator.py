# Simple Calculator in Python

def add(x, y):
    return x + y   # adds two numbers

def subtract(x, y):
    return x - y   # subtracts second number from first

def multiply(x, y):
    return x * y   # multiplies two numbers

def divide(x, y):
    if y == 0:     # avoid dividing by zero
        return "Error! Division by zero."
    return x / y   # divides first number by second

print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

# take input from user
choice = input("Enter choice (1/2/3/4): ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == '1':
    print("Result:", add(num1, num2))
elif choice == '2':
    print("Result:", subtract(num1, num2))
elif choice == '3':
    print("Result:", multiply(num1, num2))
elif choice == '4':
    print("Result:", divide(num1, num2))
else:
    print("Invalid input")

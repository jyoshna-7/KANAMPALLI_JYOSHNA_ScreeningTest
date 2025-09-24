# Problem-1.py
# Simple Calculator using Class
class Calculator:
    def __init__(self, a, b, op):
        if op == '+':
            print("Result:", a + b)
        elif op == '-':
            print("Result:", a - b)
        elif op == '*':
            print("Result:", a * b)
        elif op == '/':
            if b != 0:
                print("Result:", a / b)
            else:
                print("Error! Division by zero")
        else:
            print("Invalid operator")


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Select operation: +, -, *, /")
op = input("Enter operator: ")
Calculator(a, b, op)

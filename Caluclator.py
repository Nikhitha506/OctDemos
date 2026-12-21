a = float(input("Enter first number: "))
b = float(input("Enter second number: "))


def add (a,b):
    return a + b

def subtract (a,b):
    return a - b

def multiply (a,b):
    return a * b

def divide (a,b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def Calculate (a,b,operation):
    if operation == "add":
        return add(a,b)
    elif operation == "subtract":
        return subtract(a,b)
    elif operation == "multiply":
        return multiply(a,b)
    elif operation == "divide":
        return divide(a,b)
    else:
        return "Error: Invalid operation."

result = Calculate(a, b, "add")
print(result)

result1 = Calculate(a, b, "subtract")
print(result1)

result2 = Calculate(a, b, "multiply")
print(result2)

result3 = Calculate(a, b, "divide")
print(result3)
print("Select operation: \n 1. Add\n 2. Subtract\n 3. Multiply\n 4. Divide\n 5. Modulus\n")

def addition(n1, n2):
    add = n1 + n2
    symbol = "+"
    return add, symbol
def subtraction(n1, n2):
    sub = n1 - n2
    symbol = "-"
    return sub, symbol
def multiplication(n1, n2):
    mul = n1 * n2
    symbol = "*"
    return mul, symbol
def division(n1, n2):
    try:
        div = n1 / n2
        symbol = "/"
        return div, symbol
    except ZeroDivisionError:
        return "Value of second number can not be 0", None
def modulus(n1, n2):
    try:
        mod = n1 % n2
        symbol = "%"
        return mod, symbol
    except ZeroDivisionError:
        return "Value of second number can not be 0", None

try:
    operator = int(input("Enter choice (1/2/3/4/5): "))
    if operator < 1 or operator > 5:
        raise ValueError("Operator must be between 1 to 5.")
    
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
    except ValueError:
        print("Numbers must be an integer.")
        exit()

    if operator == 1:
        result = addition(num1, num2)
    elif operator == 2:
        result = subtraction(num1, num2)
    elif operator == 3:
        result = multiplication(num1, num2)
    elif operator == 4:
        result = division(num1, num2)
    elif operator == 5:
        result = modulus(num1, num2)

    if result[1] is None:
        print(result[0])
    else:
        print(f"{num1} {result[1]} {num2} = {result[0]}")

except ValueError as op:
    print(op)




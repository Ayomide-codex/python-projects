def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: cannot divide by zero."
    return a / b

def get_number(prompt):
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("That is not a number. Try again.")

print("Simple Calculator")
print("Operations: + - * /   (type q to quit)")

while True:
    op = input("Choose an operation: ")

    if op == "q":
        print("Goodbye.")
        break

    if op not in ["+", "-", "*", "/"]:
        print("Invalid operation. Use + - * / or q.")
        continue

    a = get_number("First number: ")
    b = get_number("Second number: ")

    if op == "+":
        result = add(a, b)
    elif op == "-":
        result = subtract(a, b)
    elif op == "*":
        result = multiply(a, b)
    else:
        result = divide(a, b)

    print("Result: " + str(result))
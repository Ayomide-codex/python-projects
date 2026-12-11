import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for i in range(length):
        password = password + random.choice(characters)
    return password

def check_strength(password):
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    for char in password:
        if char.islower():
            has_lower = True
        elif char.isupper():
            has_upper = True
        elif char.isdigit():
            has_digit = True
        else:
            has_symbol = True

    score = 0
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if has_lower:
        score += 1
    if has_upper:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    if score <= 3:
        return "Weak"
    elif score <= 5:
        return "Medium"
    else:
        return "Strong"

def get_length():
    while True:
        text = input("Password length (8 to 64): ")
        if text.isdigit() and 8 <= int(text) <= 64:
            return int(text)
        print("Enter a whole number between 8 and 64.")

print("Password Tool")

while True:
    print("")
    print("1. Generate a password")
    print("2. Check a password")
    print("3. Quit")
    choice = input("Choose 1, 2 or 3: ")

    if choice == "1":
        length = get_length()
        password = generate_password(length)
        print("Generated password: " + password)
        print("Strength: " + check_strength(password))
    elif choice == "2":
        password = input("Enter a password to check: ")
        print("Strength: " + check_strength(password))
    elif choice == "3":
        print("Goodbye.")
        break
    else:
        print("Invalid choice.")
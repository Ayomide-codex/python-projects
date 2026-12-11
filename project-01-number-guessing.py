import random

def play():
    secret = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    print("Guess the number between 1 and 100. You have 7 attempts.")

    while attempts < max_attempts:
        guess_text = input("Your guess: ")
        if not guess_text.isdigit():
            print("Enter a whole number.")
            continue
        guess = int(guess_text)
        attempts += 1
        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print("Correct! You got it in " + str(attempts) + " attempts.")
            return

    print("Out of attempts. The number was " + str(secret) + ".")

while True:
    play()
    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing.")
        break
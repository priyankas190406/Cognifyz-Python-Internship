import random

start = int(input("Enter starting range: "))
end = int(input("Enter ending range: "))

number = random.randint(start, end)

print(f"\nGuess a number between {start} and {end}")

attempts = 0

while True:
    guess = int(input("Your Guess: "))
    attempts += 1

    if guess < number:
        print("Too Low!")

    elif guess > number:
        print("Too High!")

    else:
        print(f"Correct! You guessed it in {attempts} attempts.")
        break
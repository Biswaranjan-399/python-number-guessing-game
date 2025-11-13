import random  # Imports the 'random' module to generate a random number

# --- Game Setup ---
# Generate a random integer between 0 and 10 (inclusive) for the computer's secret number.
i = random.randint(0, 10)

# Initializes the user's guess variable to a value outside the range (0-10)
# to ensure the 'while' loop starts correctly.
guess = -1

# Initializes a counter to track the number of attempts the user has made.
c = 1

# --- Main Game Loop ---
# The loop continues as long as the user's guess is NOT equal to the secret number (i).
while (guess != i):
    # Prompts the user to enter their guess and converts the input to an integer.
    guess = int(input("Enter your guess: "))

    # Check if the guess is too low
    if (guess < i):
        print("guess more higher")
        c += 1  # Increment the counter for the next attempt

    # Check if the guess is too high
    elif (guess > i):
        print("guess more lower")
        c += 1  # Increment the counter for the next attempt


# --- Game End ---
# This code runs only when the 'while' loop condition (guess != i) becomes False,
# meaning the user has guessed the correct number.
print(f"you guess the number {i} right exactly {c} guesses")

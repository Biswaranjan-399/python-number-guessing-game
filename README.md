# 🔢 Guess the Number Game

A classic, terminal-based game written in Python where the user attempts to guess a random number selected by the computer within a specified range.

## ✨ Project Highlights

This project demonstrates core programming fundamentals in Python:

* **Randomization:** Utilizing the `random.randint()` function to select a secret number.
* **Control Flow (Loops):** Using a `while` loop to ensure the game continues until the correct number is guessed.
* **Conditionals:** Using `if/elif` statements to provide feedback to the user ("higher" or "lower").
* **Iteration Tracking:** Counting the total number of attempts the user needed to succeed.

## 🚀 How to Play

### Prerequisites

You only need **Python 3** installed on your machine.

### Execution

1.  **Save the file:** Ensure your Python code (e.g., `guess_number.py`) is saved locally.
2.  **Open your terminal** or command prompt.
3.  Navigate to the directory where the file is saved.
4.  Run the game using the Python interpreter:

    ```bash
    python guess_number.py
    ```

### Gameplay Instructions

1.  The computer chooses a random number between **0 and 10** (inclusive).
2.  You will be prompted to enter your guess.
3.  The game provides hints: "guess more higher" or "guess more lower."
4.  The game ends when you guess the correct number, and it announces how many attempts you took!

## 💡 Code Logic

The game uses a **`while (guess != i)`** loop which serves as the primary game control structure, only terminating once the user's input matches the secret number `i`.

## 🤝 Next Steps

This project is a perfect starting point for further development. Possible features to add include:

* Allowing the user to set the number range (e.g., 1 to 100).
* Implementing a limited number of guesses.
* Adding user input validation (to ensure only numbers are entered).

import random

def guess_the_number():
    """
    A simple number guessing game.
    The computer picks a number and the user has to guess it.
    """
    # Generate a random integer between 1 and 100 (inclusive).
    secret_number = random.randint(1, 100)
    guesses_left = 10
    
    print("--- Guess the Number! ---")
    print(f"I'm thinking of a number between 1 and 100. You have {guesses_left} guesses.")
    
    # Loop as long as the user has guesses remaining.
    while guesses_left > 0:
        # --- Get and Validate User Input ---
        try:
            # Prompt the user for their guess.
            guess_str = input("Enter your guess: ")
            # Cast the input string to an integer.
            guess = int(guess_str)
        except ValueError:
            # Handle cases where the input is not a valid number.
            print("Invalid input. Please enter a whole number.")
            continue

        # Decrement the number of guesses left.
        guesses_left -= 1

        # --- Compare Guess to Secret Number ---
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            # If the guess is correct, congratulate the user and exit the loop.
            print(f"You got it! The secret number was {secret_number}.")
            break
        
        # If the user has more guesses, let them know how many are left.
        if guesses_left > 0:
            print(f"You have {guesses_left} guesses left.")
        # If they have no guesses left, inform them they lost.
        else:
            print("\nYou've run out of guesses! You lose.")
            print(f"The secret number was {secret_number}.")


# --- Run the Game ---
if __name__ == "__main__":
    guess_the_number()
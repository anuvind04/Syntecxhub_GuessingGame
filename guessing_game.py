import random


def get_range(difficulty):
    """Return (low, high) based on difficulty level."""
    ranges = {
        '1': (1, 20),    # Easy
        '2': (1, 50),    # Medium
        '3': (1, 100),   # Hard
    }
    return ranges.get(difficulty, (1, 50))


def play_round(low, high):
    secret = random.randint(low, high)
    attempts = 0
    max_attempts = 7

    print(f"\nI'm thinking of a number between {low} and {high}.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        guess_input = input("Your guess: ").strip()

        if not guess_input.isdigit():
            print("Please enter a valid whole number.\n")
            continue

        guess = int(guess_input)
        attempts += 1

        if guess < secret:
            print(f"Too low! ({max_attempts - attempts} attempts left)\n")
        elif guess > secret:
            print(f"Too high! ({max_attempts - attempts} attempts left)\n")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.\n")
            return

    print(f"Out of attempts! The number was {secret}.\n")


def main():
    print("=== Number Guessing Game ===")
    while True:
        print("\nChoose difficulty:")
        print("1. Easy (1-20)")
        print("2. Medium (1-50)")
        print("3. Hard (1-100)")
        difficulty = input("Enter choice (1/2/3): ").strip()

        low, high = get_range(difficulty)
        play_round(low, high)

        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
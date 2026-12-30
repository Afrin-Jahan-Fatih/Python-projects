import random
attempts = 7

def game_rules():
    print("Welcome to NUMBER GUESSING GAME \nI have selected a number between 1 and 100\nYou have 7 attempts to guess it")

def play_game(number, attempt=1):
    if attempt>attempts:
        print("\n\nGAME OVER!!! \nThe correct number was : ",number)
        return
    guess=input(f"Attempt {attempt}/7 - Enter your guess: ")
    try:
        guess = int(guess)
    except ValueError:
        print("\nPlease enter a valid number.")
        return play_game(number, attempt)
    if guess<1 or guess>100:
        print("\nPlease Enter a Number Between 1 and 100")
        return play_game(number,attempt)

    if guess<number:
        print("\nYour guess is too low. Try again.")
        return play_game(number, attempt + 1)
    elif guess>number:
        print("\nYour guess is too high. Try again.")
        return play_game(number, attempt + 1)
    else:
        print(f"\nCongratulations! You guessed the number {number} correctly in {attempt} attempts.")
        return

random_number = random.randint(1,100)
game_rules()
play_game(random_number)
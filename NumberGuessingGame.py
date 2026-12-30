import random
attempts = 5

def game_rules():
    print("Welcome to NUMBER GUESSING GAME \nI have selected a number between 1 and 100\nYou have 5 attempts to guess it")

def play_game(number, attempt=1):
    if attempt>attempts:
        print("\n\nGAME OVER!!! \nThe correct number was : ",number)
        return
    guess=input(f"Attempt {attempt}/5 - Enter your guess: ")
    try:
        guess = int(guess)
    except ValueError:
        print("\nPlease enter a valid number.")
        return play_game(number, attempt)
    if guess<1 or guess>100:
        print("\nPlease Enter a Number Between 1 and 100")
        return play_game(number,attempt)

    if guess<number:
        


random_number = random.randint(1,100)
game_rules()
play_game(random_number)
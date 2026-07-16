import random


def check_answer(user_guess,actual_answer,turns):
    """Checks answer agianst guess and return the numbers of term remaining."""
    if user_guess > actual_answer:
        print("Too High")
        return turns - 1
    elif user_guess < actual_answer:
        print("Too Low")
        return turns - 1
    else:
        print(f"You Got it! The answer was {actual_answer}!")



EASY_LEVEL_LIVES = 10
HARD_LEVEL_LIVES = 5

def set_difficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if level == 'easy':
         return EASY_LEVEL_LIVES
    elif level == 'hard':
        return  HARD_LEVEL_LIVES


def game():
    print("WELCOME TO THE NUMBER GUESSING GAME!")
    print("I AM THINKING NUMBER OF 1 BETWEEN 100: ")
    
    turns = set_difficulty()
    guess = 0
    answer = random.randint(1,100)
    
    while guess != answer:
        print(f"You have {turns} attempts remaining to guess.")

        guess = int(input("Enter Your Guess: "))

        turns = check_answer(guess,answer,turns)
        if turns == 0 :
            print("You Ran out of guess!")
            return 
        elif guess != answer:
            print("Guess Again.")




game()

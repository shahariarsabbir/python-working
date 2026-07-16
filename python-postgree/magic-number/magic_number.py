import random

magic_number = [random.randint(0,10), random.randint(0,10)]

def ask_user_and_check_number():
    user_number = int(input("Enter number between 0 to 9: "))
    if user_number in magic_number:
        return "You got the number right number"
    if user_number not in magic_number:
        return "you quite didn't get it"

  
def run_program_x_times(chances):
    for user_attempt in range(chances):
        print("This is attempt {}".format(user_attempt))
        print(ask_user_and_check_number())
        

attempt = int(input("how many attempt will you do: "))

run_program_x_times(attempt)
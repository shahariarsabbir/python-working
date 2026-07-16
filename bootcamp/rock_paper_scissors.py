import random
rock= '''
               _    
               | |   
 _ __ ___   ___| | __
| '__/ _ \ / __| |/ /
| | | (_) | (__|   < 
|_|  \___/ \___|_|\_\

'''

paper='''
 _ __   __ _ _ __   ___ _ __ 
| '_ \ / _` | '_ \ / _ \ '__|
| |_) | (_| | |_) |  __/ |   
| .__/ \__,_| .__/ \___|_|   
| |         | |              
|_|         |_|      

'''

scissors='''
          _                        
         (_)                       
 ___  ___ _ ___ ___  ___  _ __ ___ 
/ __|/ __| / __/ __|/ _ \| '__/ __|
\__ \ (__| \__ \__ \ (_) | |  \__ \
|___/\___|_|___/___/\___/|_|  |___/

'''
game_image=[rock,paper,scissors]
user_choice=int(input("What do you choose ? Type 0 for Rock, 1 for Paper, 2 for scissors.\n"))
# 0, 1, 2
print(game_image[user_choice] )
computer_choice=random.randint(0,2)
print("computer choose:")
print(game_image[computer_choice])

if user_choice < 0 or user_choice >=3 :
    print("You type an invalid number. You Lose !")
elif user_choice == 0 and computer_choice == 2:
    print("You Win!")
elif computer_choice > user_choice:
    print("You Lose!")
elif computer_choice == user_choice:
    print("It's a Draw!")
elif user_choice > computer_choice:
    print("You Win!")

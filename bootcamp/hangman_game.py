import random

print(""" _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                       
""")
lives=6
print("<<<<<<<<<<<<*** 6 lives To Test  <<<<<<<<<<<<***")
word_list=['aarvark','camel','baboon']
choosen_word=random.choice(word_list)
print(choosen_word)

game_over=False
correct_letter=[]

placeholder=""

word_lenght=len(choosen_word)
for position in range(word_lenght):
    placeholder+="_ "

print(placeholder)

while not game_over:
    guess=input("Guess a letter: ").lower()
 
    display=""
    for letter in choosen_word:
        if letter == guess:
            display+=letter
            correct_letter.append(guess)
        elif letter in correct_letter:
            display+=letter 
        else:
            display+='_ '
    print("Word Guess to: "+display)

    if guess not in choosen_word:
        lives-=1
        if lives==0:
            game_over=True
    
    if "_" not in display:
        game_over=True
        print("You Win.")



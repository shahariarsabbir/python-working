print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_______/
*******************************************************************************
''')
print("Welcome To Treasure Island.\nYou mission is find the treasure.\n")
print("You are at a cross road . Where do you want to go? ")
print('      Type "Left" or "Right" ')
side=str(input())
if side == 'left':
    lake=(input('---You\'ve come to a lake.\n'
    '---There is an island in the middle of the lake.\n'
    '---Type "wait" to wait for boat. Type "swim" to swim across.').lower())
    if lake == 'wait':
        door_choice=input("---You arrived at island unharmed.\n "
        "---There is house with 3 doors.\n"
        "---one red, one blue, one yellow\n "
        "---Which colour do you choose?\n").lower()
        if door_choice == 'red':
            print("BUMED BY FIRE! GAME OVER !!")
        elif door_choice == 'blue':
            print("YEATEN BY BEASTS ! GAME OVER !!")
        elif door_choice == 'yellow':
            print("*** YOU WIN ***")
        else:
            print("The door doesn't exists!")
    else:
        print("YOU GOT ATTACKED BY AN ANGRY TROUT. GAME OVER !!")
else:
    print("YOU FELL INTO A HOLE ! GAME OVER !!")


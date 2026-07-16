import random 
import art


def deal_card():
    # Return a random card from the deck
    cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]
    card=random.choice(cards)
    return card


def calculate_score(cards):
    # Take a list of card and return the score of cards 
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    
    return sum(cards)


def compare(u_score,c_score):
    if c_score == u_score:
        return "Drawn"
    elif c_score == 0:
        return "Lose, Oppennet has balckjack."
    elif u_score == 0:
        return "You win with a blackjack."
    elif c_score > 21:
        return "Opponent went over, You win."
    elif u_score > 21: 
        return "You went over, you Lose."
    elif u_score > c_score:
        return "You Win"
    else:
        return "You Lose"


def play_game():

    print(art.card)
    users_cards=[]
    computer_cards=[]
    computers_score = -1
    user_score = -1
    is_game_over = False

    for _ in range(2):
        users_cards.append(deal_card())
        computer_cards.append(deal_card())
    while not is_game_over:
        user_score = calculate_score(users_cards)
        computers_score = calculate_score(computer_cards)
        print(f"Your card: {users_cards}, Current Score: {user_score}.")
        print(f"computer's first card: {computer_cards[0]}")

        if computers_score == 0 or user_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card or Type 'n' to pass: ")
            if user_should_deal == 'y':
                users_cards.append(deal_card())
            else:
                is_game_over = True

    while computers_score != 0 and computers_score < 17:
        computer_cards.append(deal_card())
        computers_score = calculate_score(computer_cards)

    print(f"Your Final hand is {users_cards}, Your Final score: {user_score}")
    print(f"computer Final hand is {computer_cards}, computer Final score: {computers_score}")
    print(compare(user_score,computers_score))



while input("Do You Want To Play Game Of Blackjack? Type 'y' or 'n' : ") == 'y':
    print("\n"*100)
    play_game()




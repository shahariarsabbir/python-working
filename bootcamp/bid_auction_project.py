# compare bids in dictionary

def find_Highest_bidder(bidding_dictionary):
    winner=""
    highest_bid=0
    max(bidding_dictionary)
    
    for bidder in bidding_dictionary:
        bid_amount=bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid=bid_amount
            winner=bidder
    
    print(f"The winner is {bidder} with a bid of &{highest_bid}.")


bids={}
continue_bidding=True
while continue_bidding:
    name=str(input("Enter your name: "))
    price=int(input("what is your price? $"))
    bids[name]=price
    should_continue=input("Are there any other bidders? type'yes'or'no'.\n").lower()
    if should_continue == 'no':
        continue_bidding=False
    elif should_continue == 'yes':
        print("\n"*20)


find_Highest_bidder(bids)


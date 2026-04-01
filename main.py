import random

def get_card(response):
    if answer == "yes":
        print()
        new_card= random.choice(cards)
        cards.remove(new_card)
        player_cards.append(new_card)
        player_cards.sort()
        if sum(player_cards) > 21:
            if player_cards[-1] == 11:
                player_cards[-1] = 1
                print("Your 11 became a 1")
        print("You got a " + str(new_card))
        print("total amount is " + str(sum(player_cards)))
        print()

        if sum(player_cards) >21:
            print("You lose")
            
player_cards = []
dealers_cards = []
cards = []
for i in range(4):
    cards.append(2)
    cards.append(3)
    cards.append(4)
    cards.append(5)
    cards.append(6)
    cards.append(7)
    cards.append(8)
    cards.append(9)
    for i in range(4):
        cards.append(10)
    cards.append(11)
cards.sort()    


print("user cards: ")

player_card1 = random.choice(cards)
cards.remove(player_card1)
player_cards.append(player_card1)

player_card2 = random.choice(cards)
cards.remove(player_card2)
player_cards.append(player_card2)

player_cards.sort()

if player_card2 == 11:
    if sum(player_cards) > 21:
        if player_cards[-1] == 11:
            player_cards[-1] = 1
            print("Your 11 became a 1")
print(player_cards)

print("total amount is " + str(sum(player_cards)))

print()
print("Dealers card: ")

dealers_card1 = random.choice(cards)
cards.remove(dealers_card1)

dealers_cards.append(dealers_card1)
print(dealers_cards)

print()

while sum(player_cards) <= 21:
    answer = input("Would you like another card (Answer with yes or no): ")
   
    get_card(answer)
    
    if answer == "no":
        break

if answer == "no":
    while sum(dealers_cards) < 17:
        print()
        print("Dealers cards:")
        new_card= random.choice(cards)
        cards.remove(new_card)
        dealers_cards.append(new_card)
        dealers_cards.sort()
        if sum(dealers_cards) > 21:
            if player_cards[-1] == 11:
                dealers_cards[-1] = 1
                print("His 11 became a 1")
        print("He got a " + str(new_card))
        print("Dealer total is " + str(sum(dealers_cards)))
        print()

if sum(player_cards) <= 21:
    if sum(player_cards) > sum(dealers_cards):
        print("You win")
    elif sum(player_cards) == sum(dealers_cards):
        print("Tied")
    elif sum(dealers_cards) > 21:
        print("You win")
    else:
        print("You lose")

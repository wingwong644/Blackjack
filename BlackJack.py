import random

player_total = 0
opponent_total = 0
player_card = 0
opponent_card = 0
choice = ""
risk = ""
opponent_risk = ""
winner = ""
winner_2 = ""

print("Welcome to Blackjack!")

def ace_selection():
    global player_card
    ace = int(input("Do you want to use your Ace as 1 or 11? (1/11): "))
    if ace == 1:
        player_card = 1
    elif ace == 11:
        player_card = 11

def opponent_ace_selection():
    global opponent_card
    o_ace = random.choice([1, 11])
    if o_ace == 1:
        opponent_card = 1
    elif o_ace == 11:
        opponent_card = 11

def risk_function():
    global risk
    global player_card
    risk = input("Your total is 17 or more, do you want to risk another card? (y/n): ").lower()
    if risk == "n":
        player_card = 0
    elif risk == "y":
        print("You chose to draw another card.")

def opponent_risk_function():
    global opponent_risk
    global opponent_card
    global winner_2
    global opponent_total
    global risk
    opponent_risk = random.choice(["y", "n"])
    if opponent_total > player_total:
        opponent_risk = "n"
    if opponent_risk == "n":
        opponent_card = 0
        if player_total >= 17:
            winner_2 = "Player" if player_total > opponent_total else "Opponent"
            print(f"Opponent chose to stop drawing cards, {winner_2} wins!")
    else:
        print("Opponent chose to draw another card.")

while player_total < 21 or opponent_total < 21:
    player_card, opponent_card = random.randint(1, 11), random.randint(1, 11)

    if player_total >= 17:
        risk_function()
        if risk == "n" and opponent_total >= 17:
            break
        elif risk == "n" and opponent_risk == "n":
            print("Both players chose to stop drawing cards.")
            winner = "Player" if player_total > opponent_total else "Opponent"
            print(f"{winner} wins!")
            break

    if opponent_total >= 17:
        opponent_risk_function()
        if risk == "n" and opponent_total >= 17:
            break

    if player_card == 11:
        ace_selection()
    if opponent_card == 11:
        opponent_ace_selection()

    player_total += player_card
    opponent_total += opponent_card

    print(f"Your card: {player_card}, Total: {player_total}\nOpponent's card: {opponent_card}, Total: {opponent_total}")

    if player_total > 21:
        print("You busted! Opponent wins.")
        break
    elif opponent_total > 21:
        print("Opponent busted! You win.")
        break
    if player_total == 21:
        print("Blackjack! You win!")
        break
    elif opponent_total == 21:
        print("Opponent got Blackjack! You lose.")
        break


def determine_winner(player1, player2):
    if player1 == player2:
        return "It's a tie!"
    elif (player1 == "paper" and player2 == "rock") or \
         (player1 == "scissors" and player2 == "paper") or \
         (player1 == "rock" and player2 == "scissors"):
        return "You Won!"
    else:
        return "You Lose!"

print("Welcome to Rock, Paper, Scissors (Jack and Poy)!")
print("Enter 'rock', 'paper', or 'scissors'. Type 'quit' to exit.")

while True:
    player1 = input("Player 1, enter your choice: ").lower()
    if player1 == "quit":
        break
    if player1 not in ["rock", "paper", "scissors"]:
        print("Invalid input! Try again.")
        continue

    player2 = input("Player 2, enter your choice: ").lower()
    if player2 == "quit":
        break
    if player2 not in ["rock", "paper", "scissors"]:
        print("Invalid input! Try again.")
        continue

    result = determine_winner(player1, player2)
    print(result)
    print()


import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_winner(player, computer):
    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "player"
    else:
        return "computer"

def play_game():
    print("Welcome to Rock, Paper, Scissors!")
    print("Type rock, paper, or scissors. Type q to quit.\n")

    player_score = 0
    computer_score = 0


    while True:
        player = input("Enter your choice: ").lower()

        if player == "q":   
            break

        if player not in ["rock", "paper", "scissors"]:
            print("Invalid input, try again.\n")
            continue  

        computer = get_computer_choice()
        print("Computer chose:", computer)

        winner = get_winner(player, computer)
        if winner == "player":
            print("You win this round!\n")
            player_score += 1
        elif winner == "computer":
            print("Computer wins this round!\n")
            computer_score += 1
        else:
            print("It's a tie!\n")

        
        print(f"Score -> You: {player_score} | Computer: {computer_score}")
        print("-" * 30)

  
    print("\nFinal Score -> You:", player_score, "| Computer:", computer_score)
    print("Thanks for playing!")

play_game()

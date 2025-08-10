
import random


def get_user_choice():
    choice= input("Rock,Paper,Scissors?").strip().lower()
    while choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please choose rock, paper, or scissors.")
        choice = input("Rock,Paper,Scissors?").strip().lower()
    return choice
def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])
    
def determine_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"
    
def play_game():
    print("Welcome to Rock, Paper, Scissors!")

    user_score = 0
    computer_score = 0
    round_number = 1
    while True:
        print(f"\nRound {round_number}:")
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        winner = determine_winner(user_choice, computer_choice)
        if winner == "user":
            print("You win this round!")
            user_score += 1
        elif winner == "computer":
            print("Computer wins this round!")
            computer_score += 1
        else:
            print("It's a draw!")

        
        round_number += 1
        print(f"Score - You: {user_score}, Computer: {computer_score}")

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing!")
            if user_score > computer_score:
                print("Congratulations! You are the overall winner!")
            elif user_score < computer_score:
                print("Sorry! The computer is the overall winner!")
            else:
                print("It's a tie overall!")
            break
        round_number += 1
if __name__ == "__main__":
    play_game()

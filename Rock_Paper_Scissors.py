import random
choices = ["rock", "paper", "scissors"]
computer_score = 0
user_score = 0
while computer_score < 2 and user_score < 2:
    computer = random.choice(choices)
    user = input("Enter rock, paper or scissors: ")
    if user not in choices:
        print("Invalid choice")
    else:
        print(f"You chose: {user}")
        print(f"Computer chose: {computer}")
        if user == computer:
            print("it's a tie")
        elif user == "rock" and computer == "scissors":
            print("You win this round")
            user_score += 1
        elif user == "scissors" and computer == "paper":
            print("You win this round")
            user_score += 1
        elif user == "paper" and computer == "rock":
            print("You win this round")
            user_score += 1
        else:
            print("Computer wins this round")
            computer_score += 1
    if user_score > 0 or computer_score > 0:
        print("Score")
        print(f"You: {user_score}")
        print(f"Computer: {computer_score}")
if user_score >= 2:
    print("Congratulations! You won the match.")
elif computer_score >= 2:
    print("Computer won the match.")
    
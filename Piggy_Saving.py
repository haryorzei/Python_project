print("Welcome to Piggy Savings!")
saving_goal = int(input("Enter your saving target: "))
current_bal = 0
amount = 0
while current_bal < saving_goal:
    amount = int(input("How much do you want to save? "))
    if amount < 0:
        print("Invalid Input")
    else:
        current_bal += amount
        print(f"Your saving goal is: {saving_goal}")
        print(f"Your current balance is: {current_bal}")
        extra = current_bal - saving_goal
        remaining = saving_goal - current_bal
        if current_bal < saving_goal:
            print(f"You need {remaining} more!")
        elif current_bal > saving_goal:
            print(f"Congratulations you exceeded your goal by {extra}.")
        else:
            print("Congratulations! You reached your saving goal.")

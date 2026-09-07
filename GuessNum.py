print ("Welcome to guess a number!")
secret_number = 7
guess = ""
while guess != 7:
  guess = int(input("Enter your guess "))
  if guess < 0 or guess > 10:
    print("Please enter a number between 1 and 10")
  else:
    if guess > secret_number:
        print("Too High!")
    elif guess < secret_number:
        print("Too Low!")
    else:
        print("Correct! you guessed the number!")

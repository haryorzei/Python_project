import string
import random

print("Welcome to password generator!")
user = int(input("How many characters should the password have? "))

lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
number = string.digits
symbols = string.punctuation

all_characters = lowercase + uppercase + number + symbols

count = 0
password = ""

while count < user:
    password += random.choice(all_characters)
    count += 1

print(f"Your password is: {password}")

import random

print("🎮 Welcome to Guess The Number Game!")

number = random.randint(1, 10)
attempts = 0

while True:
    guess = int(input("Guess a number between 1 and 10: "))
    attempts += 1

    if guess == number:
        print("🎉 Correct! You won!")
        print("Attempts:", attempts)
        break
    elif guess < number:
        print("📉 Too low! Try again.")
    else:
        print("📈 Too high! Try again.")
        

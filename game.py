import random
attempts = 0
max_attempts = 7
number = random.randint(1, 100)

print("Welcome to the Number Guessing Game!")
print("------------------------------------------------")
print("Instructions:")
print("1.Guess a number between 1-100.")
print("2.You have a maximum of 7 attempts.")
print("3. After each guess, you will receive a hint:")
print("   - 'Too high' if your guess is greater than the number.")
print("   - 'Too low' if your guess is smaller than the number.")
print("Good luck! Let's begin!\n")

while attempts < max_attempts:
    input1 = int(input("Guess a number between 1 and 100: "))
    attempts += 1
    if  input1 < number:
        print("Too low! Try again.")
    elif input1 > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You found it!")
        break
else:
    print(f"Game over! The correct number was", number)
    

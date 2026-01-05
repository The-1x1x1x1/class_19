import random

print("Number guessing game!! you only have three chances, so guess wisely!")
num=random.randint(1,20)
chance=0
print("Guess a number between 1- 20!")

while chance<3:
    guess=int(input("guess:"))
    if guess == num:
        print("YOU WIN!!")
        break
    elif guess < num:
        print("Your guess was too low, try a number higher than ", guess)
    else:
        print("your guess was too high, try a number lower than ", guess)
    chance += 1
if not chance<3:
    print("YOU LOSE! THE NUMBER WAS: ", num)
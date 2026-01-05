import random

opt = ["rock","paper","scissors"]
user = input("choose rock paper or scissors!")
comp=random.choice(opt)
print(f"you chose: {user} computer chose: {comp}")
if user==comp:
    print("its a tie!")
elif user=="paper" and comp=="rock":
    print("Paper beats rock, you win...")
elif user=="rock" and comp=="scissors":
    print("rock beats scissors, you win...")
elif user=="scissors" and comp=="paper":
    print("scissors beats paper, you win...")
else:
    print("HAHA I WIN!")
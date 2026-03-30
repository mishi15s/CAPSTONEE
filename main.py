import random
rps=["rock","paper","scissor"]
print("Welcome to rock paper scissors🪨📃✂️")
while True:
    compcho=random.choice(rps)
    user=input("Enter your choice(rock, paper, scissor): ").lower()
    print(f"Computer chose {compcho}")
    print(f"You chose {user}")
    if user==compcho :
        print("Its a tie🪢")
    elif user=="scissor" and compcho=="paper":
        print("SCISSOR CUTS PAPER.yOU WIN🏆")
    elif user=="paper" and compcho=="rock":
        print("paper covers rock.yOU WIN🏆")
    elif user=="rock" and compcho=="scissor":
        print("rock destroys scissor.yOU WIN🏆")
    else:
        print("You lose❌")
    c=input("Do you want to continue(Y/N):").upper()
    if c=="N":
        print("Good bye🙋")
        break
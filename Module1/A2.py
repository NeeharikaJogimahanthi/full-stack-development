import random
print("*"*10 + " NUMBER GUESSING GAME " + "*"*10)
while True:
    target = random.randint(1,100)
    attempts = 0
    print("I have selected a number between 1 and 100")
    print("You Have Only 5 Attempts to Guess the Number!")
    while attempts < 5:
        guess = int(input("enter the number you guessed: "))
        attempts +=1
        print("Attempt", attempts, "of 5")
        if guess == target:
            print("Congratulations! You guessed the number ", target)
            break
        elif guess < target:
            print("Too Low!")
        else:
            print("Too High!")
        if abs(guess - target) <= 10:
            print("Hot! your very close")
        else:
            print("Cold! your very far")
    else:
        print("Sorry! You have used all your attempts.",target)
    replay = input("Do you want to play again? (yes/no): ")
    if replay.lower() != "yes":
        print("Thank you for playing!")
        break       

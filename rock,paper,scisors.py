import random
userScore = 0
cpScore = 0
rock = 1
paper = 2
scissors = 3

while userScore != 3 or cpScore != 3:
    randomNumber = random.randint(1, 3)
    print("CpScore = :", cpScore)
    print("userScore = :", userScore)

    if userScore == 3 or cpScore == 3:
        exit()

    Player_Guess = int(input("Rock(1), Paper(2), Scissors(3) "))

    if Player_Guess == randomNumber:
        print("Tie")

    elif Player_Guess == 2 and randomNumber == 3:
        randomNumber = random.randint(1, 3)
        print("unlucky, computer wins")
        cpScore += 1

    elif Player_Guess == 1 and randomNumber == 2:
        randomNumber = random.randint(1, 3)
        print("unlucky, the computer wins")
        cpScore += 1
    elif Player_Guess == 3 and randomNumber == 1:
        randomNumber = random.randint(1, 3)
        print("unlucky, computer wins")
        cpScore += 1

    elif randomNumber == 2 and Player_Guess == 3:
        randomNumber = random.randint(1, 3)
        print("you win, not bad")
        userScore += 1
    elif randomNumber == 1 and Player_Guess == 2:
        randomNumber = random.randint(1, 3)
        print("you win, nice")
        userScore += 1
    elif randomNumber == 3 and Player_Guess == 1:
        randomNumber = random.randint(1, 3)
        print("you win, Dang")
        userScore += 1

    if userScore == 3:
        print("your score is 3, so you won")
    elif cpScore == 3:
        print("The computer score is 3, so you lost")
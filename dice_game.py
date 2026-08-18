import random

dice_sides = [1, 2, 3, 4, 5, 6]

def dice1():
    res = random.choice(dice_sides)
    return res

def dice2():
    res = random.choice(dice_sides)
    return res

result1 = dice1()
result2 = dice2()
first_roll = result1 + result2

goals = [4, 5, 6, 8, 9, 10]
victory = False

for i in goals:
    if first_roll == i:
        print("The sum of dice is ", result1, " + " , result2, " = ", 
first_roll)
        print("Your new goal is ", first_roll)

        while not victory:
            result1 = dice1()
            result2 = dice2()
            add = result1 + result2
            print("The sum of dice is ", result1, " + ", result2, " = ", 
add)
            if add == i:
                victory = True
                print("You won!")
                break
            if add == 7:
                victory = True
                print("You lost:(")
                break


if first_roll == 7 or first_roll == 11:
    print("The sum of dice is ", result1, " + " , result2, " = ", 
first_roll)
    print("You won!")
if first_roll == 2 or first_roll == 3 or first_roll == 12:
    print("The sum of dice is ", result1, " + " , result2, " = ", 
first_roll)
    print("You lost:(")


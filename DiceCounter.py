import random

roll = []

dice = int(input("How many rolls would you like to do? "))
for num in range(1, dice + 1):
    number = random.randint(1, 6)
    roll.append(number)

print("You rolled...")
for x in range(1,7):
    prob = roll.count(x)/dice * 100
    print(f"{x}: {roll.count(x)} times ({prob:.2f}%)")

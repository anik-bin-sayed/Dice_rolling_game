import random

def dice_roll():
    dice = random.randint(1, 6)
    return  dice

while True:
    input("Press enter to continue...")

    result  = dice_roll()
    print(f"\nYour result is {result}\n")

    input_1 = input("Do you want to add another number? (y/n): ")

    if input_1 == "n":
        print("\nThank you for playing")
        break
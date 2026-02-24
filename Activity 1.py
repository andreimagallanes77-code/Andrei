print("HELLO GOOD DAY!, WELCOME TO MY SIMPLE DICE PROGRAM! ")

import random
import time

dice_art = {
    1: "[ 1 ]",
    2: "[ 2 ]",
    3: "[ 3 ]",
    4: "[ 4 ]",
    5: "[ 5 ]",
    6: "[ 6 ]"

}

print("=======================================")
print("        🎲 DICE ROLLER 🎲     ")
print("=======================================")
print()
print()
print("---------------------------------------")
print("This program simulates rolling a dice.")
print("You can roll one or multiple dice.")
print("---------------------------------------")

while True:

    print("\nMenu Options:")
    print("1 - Roll the Dice")
    print("2 - Exit Program")

    user_choice = input("Enter your choice (1 or 2): ")

    if user_choice == "1":

        try:
            number_of_dice = int(input("\nHow many dice would you like to roll? "))
            print("\nRolling the dice...")
            time.sleep(1.5)

            total_score = 0

            print("\n----------- RESULT -----------")

            for count in range(1, number_of_dice + 1):

                roll_result = random.randint(1, 6)
                total_score = total_score + roll_result

                print("Dice number", count, "shows:", dice_art[roll_result])
                time.sleep(0.5)

            print("--------------------------------")
            print("Total Score:", total_score)
            print("--------------------------------")

        except ValueError:
            print("\nInvalid input! Please enter a valid number.")

    elif user_choice == "2":
        print("\nThank you for using my Dice Roller Program!")
        print("Program will now exit...")
        break

    else:
        print("\nInvalid option. Please choose 1 or 2.")
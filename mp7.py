print("     Problem I    .")
print("")
num = float(input("Enter a Number: "))
print("")
if num ==0:
    print("The Number is zero")
elif num <0:
    print("The Number is Negative")
else:
    print("The Number is Positive")
print("")

print("      Problem II    .")
print("")
num2 = int(input("Enter a number: "))
if num2 % 2 ==0:
    print(num2, "is even.")
else:
    print(num2, "is odd.")
print("")

print("       Problem III    .")
print("")

age = int(input("Enter your Age: "))
if age >=18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
print("")

print("      Problem IV    .")
print("")
grade = int(input("Enter your grade (0-100): "))
if grade >= 90:
    print("Excellent")
elif grade >= 80:
    print("Very good")
elif grade >= 70:
    print("Good")
elif grade >= 60:
    print("Needs Improvement")
else:
    print("Failed")
print("")

print("       Problem V.  ")
amount = float(input("Enter your total purchased amount: "))
discount = 10
discounted = amount * (discount / 100)
FinalPrize = amount - discounted
if amount >= 1000:
    print("Discounted amount: ",FinalPrize)
else:
    print("No discount")
print("")

print("       Problem VI    .")
print("")
first = int(input("Enter first number: "))
second = int(input("Enter second number: "))
third = int(input("Enter third number: "))
if first > second and first > third:
    print("The largest number is: ",first)
elif second > first and second > third:
    print("The largest number is: ",second)
elif third > first and third > second:
    print("The largest number is: ", third)
else:
    print("Two or more numbers are equal")
print("")

print("       Problem VII    .")
print("")
first = int(input("Enter first number: "))
salary = int(input("Enter salary: "))
years = int(input("Enter years of service: "))
bonus = salary * (10 / 100)
Bonus2 = salary * (5 / 100)
if years >= 10:
    print("Final salary with bonus:", salary + bonus)
elif 5 <= years < 10:
    print("Final salary with bonus:", salary + Bonus2)
else:
    print("No bonus:(")
print("")

print("       Problem VIII   .")
print("")
print("ATM Menu:")
print("1. Balance Inquiry")
print("2. Deposit")
print("3. Withdraw")
print("4. Exit")
choice = int(input("Enter your choice: "))
if choice == 1:
    print("You chose Balance Inquiry")
elif choice == 2:
    print("You chose Deposit")
elif choice == 3:
    print("You chose Withdraw")
elif choice == 4:
    print("You chose Exit")
else:
    print("Invalid choice")
print("Thank You for using ATM")
print("")

print("   Problem IX    .")
print("")
print("Beverages:")
print("1. coke")
print("2. sprite")
print("3. royal")
print("4. water")
print("5. coffee")
choice2 = int(input("input number of beverage choice: "))
if choice2 == 1:
    print("You chose COKE")
elif choice2 == 2:
    print("You chose SPRITE")
elif choice2 == 3:
    print("You chose ROYAL")
elif choice2 == 4:
    print("You chose WATER")
elif choice2 == 5:
    print("You chose COFFEE")
else:
    print("Invalid choice")
print()
print("       Problem X")
print("----------------ZODIAC SINGS-----------------:")
print("Aries, Taurus, Gemini, Cancer, Leo, Virgo,")
print("Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces ")
choice3 = input("Your zodiac sign: ")
if choice3 == "Aries":
    print("Your horoscope: You’re full of energy today! Take the lead, but remember to listen to others before charging ahead.")
elif choice3 == "Taurus":
    print("Your horoscope: Stay calm and steady. A small reward or good news might come your way patience pays off.")
elif choice3 == "Gemini":
    print("Your horoscope: Expect fun conversations and new ideas. Just be careful not to scatter your attention too much.")
elif choice3 == "Cancer":
    print("Your horoscope: Focus on your emotions today. Someone close to you might need your care or understanding.")
elif choice3 == "Leo":
    print("Your horoscope: Your confidence shines! Use it to inspire")
elif choice3 == "Virgo":
    print("Your horoscope: Details matter now. Organize your space or finish something you’ve been putting off. Satisfaction follows.")
elif choice3 == "Libra":
    print("Your horoscope: Balance is key. A decision may test your fairness trust your sense of harmony.")
elif choice3 == "Scorpio":
    print("Your horoscope: Your instincts are sharp. Follow your gut, but keep your emotions in check for best results.")
elif choice3 == "Sagittarius":
    print("Your horoscope: Adventure calls! Try something new or step outside your routine it could spark excitement.")
elif choice3 == "Capricorn":
    print("Your horoscope: Hard work is paying off. Stay focused and keep your eyes on the goal — success is near.")
elif choice3 == "Aquarius":
    print("Your horoscope: Your creativity is flowing. Think differently and share your unique ideas; people are ready to listen.")
elif choice3 == "Pisces":
    print("Your horoscope: You’re extra intuitive today. Dreams or gut feelings could guide you toward the right choice.")
else:
    print("invalid Zodiac sign :)) ")

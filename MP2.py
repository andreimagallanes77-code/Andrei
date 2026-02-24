# ACTIVITY 2 PROGRAMMING LOGIC AND DESIGN
print("")
print("")
print("CALCULATOR")
print("")
while True:
    print("AVAILABLE OPERATION")
    print("For addition use the symbol '+' ")
    print("For subtraction use the symbol '-' ")
    print("For multiplication use the symbol '*' ")
    print("For division use the symbol '/' ")
    print("For modulus use the symbol '%' ")
    print("For exponent use the symbol '**' ")
    print("For reciprocal enter 'RECIPROCAL'")
    print("")
    print("For n-th root enter 'ROOT' ")
    print("")
    choice = input('Enter what operation you want to use: ')

    if choice == "+":
        firstNumber = float(input("Enter the first number: "))
        secondNumber = float(input("Enter the second number: "))
        result = firstNumber + secondNumber
        print(" The sum is", result)
    if choice == "-":
        firstNumber = float(input("Enter the first number: "))
        secondNumber = float(input("Enter the second number: "))
        result = firstNumber - secondNumber
        print(" The difference is", result)
    if choice == "*":
        firstNumber = float(input("Enter the first number: "))
        secondNumber = float(input("Enter the second number: "))
        result = firstNumber * secondNumber
        print(" The product is", result)
    if choice == "/":
        firstNumber = float(input("Enter the first number: "))
        secondNumber = float(input("Enter the second number: "))
        if secondNumber != 0:
            result = firstNumber / secondNumber
            print(" The quotient is", result)
        else:
            print('" INVALID INPUT!"')
    if choice == "%":
        firstNumber = float(input("Enter the first number: "))
        secondNumber = float(input("Enter the second number: "))
        result = firstNumber % secondNumber
        print(" The remainder is", result)
    if choice == "**":
        firstNumber = float(input("Enter the first number: "))
        secondNumber = float(input("Enter the second number: "))
        result = firstNumber ** secondNumber
        print(" The answer is", result)
    print("")
    print("")

    if choice == "RECIPROCAL":
        firstNumber = float(input("Enter the number: "))
        if firstNumber != 0:
            print(" The reciprocal is", 1 / firstNumber)
        else:
            print("INVALID INPUT!")

    if choice == "ROOT":
        firstNumber = float(input("Enter the number: "))
        secondNumber = float(input("Enter the root: "))
        if secondNumber != 0:
            print(f"{secondNumber}-the root of {firstNumber}:", firstNumber ** (1 / secondNumber))



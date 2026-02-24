print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Modulus")
print("6. Exponents")
print("7. Reciprocal")
print("8. Root")
option = int(input("Choose an operation: "))

if (option in [1,2,3,4,5,6,7]):
            num1 = int(input("Enter first number: "))
            num2: int = int(input("Enter second number: "))

            if (option == 1):
                result = num1 + num2
                print("result is: ", result)
            elif (option == 2):
                result = num1 - num2
                print("result is: ", result)
            elif (option == 3):
                result = num1 * num2
                print("result is: ", result)
            elif (option == 4):
                result = num1 / num2
                print("result is: ", result)
            elif (option == 5):
                result = num1 % num2
                print("result is: ", result)
            elif (option == 6):
                result = num1 ** num2
                print("result is: ", result)

elif option == 7: # Reciprocal
    num1 = int(input("Enter a number: "))
    result = 1 / num1
    print("result is: ", result)

elif option == 8: # Root
    num1 = int(input("Enter a number: "))
    result = num1 ** 0.5
    print("result is: ", result)

                
                


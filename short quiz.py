# # 1. Print Numbers 1 to 10 (for loop)
# print("\n1. Numbers 1 to 10:")
# for i in range(1, 11):
#     print(i, end=" ")
# print()
#
#  # 2. Sum of First 10 Natural Numbers
# print("\n2. Sum of first 10 natural numbers:")
# total = 0
# for i in range(1, 11):
#     total += i
# print("Sum =", total)

# # 3. Multiplication Table of a Given Number (for loop)
# print("\n3. Multiplication Table of a Given Number:")
# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")

# # 4. Print Even Numbers from 1 to 20
# print("\n4. Even numbers 1–20:")
# i = 2
# while i <= 20:
#     print(i, end=" ")
#     i += 2
# print()

# # 5. Countdown
# print("\n5. Countdown:")
# count = 10
# while count > 0:
#     print(count, end=" ")
#     count -= 1
# print("\nBlast Off!")

# # 6. Factorial of a Number
# print("\n6. Factorial of 5:")
# num = 5
# factorial = 1
# for i in range(1, num + 1):
#     factorial *= i
# print("Factorial of", num, "is", factorial)

# # 7. Sum of Digits
# print("\n7. Sum of digits in 1234:")
# num = 1234
# sum_digits = 0
# while num > 0:
#     digit = num % 10
#     sum_digits += digit
#     num //= 10
# print("Sum of digits =", sum_digits)

# 8. Reverse a String
print("\n8. Reverse the word 'MEOW MEOW':")
word = "MEOW MEOW"
reversed_word = ""
for ch in word:
    reversed_word = ch + reversed_word
print("Reversed:", reversed_word)

# # 9. Fibonacci Sequence
# print(" First 10 Fibonacci numbers:")
# n = 10
# a, b = 0, 1
# count = 0
# while count < n:
#     print(a, end=" ")
#     a, b = b, a + b
#     count += 1
# print()

# # 10. Prime Numbers from 1 to 50
# print("\n10. Prime numbers 1–50:")
# for num in range(2, 51):
#     for i in range(2, num):
#         if num % i == 0:
#             break
#     else:
#         print(num, end=" ")
# print()


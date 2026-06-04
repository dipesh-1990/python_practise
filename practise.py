# Simple python code for prime number
# num = int(input("Enter a number: "))

# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "is not a prime number")
#             break
#     else:
#         print(num, "is a prime number")
# else:
#     print(num, "is not a prime number")

# Simple python code for factorial
# num = int(input("Enter a number: "))

# factorial = 1

# for i in range(1, num + 1):
#     factorial = factorial * i

# print("Factorial =", factorial)

# Simple python code Palendrome
# text = input("Enter a string: ")

# if text == text[::-1]:
#     print("Text is Palindrome")
# else:
#     print("Text is Not a Palindrome")

# Simple python code for Fibonnaci
# n = int(input("Enter the number of terms: "))

# a, b = 0, 1

# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# Simple python code for Arm strong number
# num = int(input("Enter a number: "))

# sum = 0
# temp = num

# while temp > 0:
#     digit = temp % 10
#     sum = sum + digit ** 3
#     temp = temp // 10

# if num == sum:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")

# Simple python code for sum of digits
# num = int(input("Enter a number: "))

# sum = 0

# while num > 0:
#     digit = num % 10
#     sum = sum + digit
#     num = num // 10

# print("Sum of digits =", sum)

# write a python code to print string in reverse order

# text = input("Enter a string: ")

# print("Reversed string:", text[::-1])

# python code to print list of colours in ascending or descending order 
# colors = ["Red", "Blue", "Green", "Yellow", "Black"]

# Ascending Order
# colors.sort()
# print("Ascending Order:", colors)

# Descending Order
# colors.sort(reverse=True)
# print("Descending Order:", colors)

# # using sorted():
# colors = ["Red", "Blue", "Green", "Yellow", "Black"]

# print("Ascending:", sorted(colors))
# print("Descending:", sorted(colors, reverse=True))

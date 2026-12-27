# marks = int(input("Enter marks: "))
#
# print(marks >= 40)

# Operator                Meaning                     Example                 Result
# ==                      Equal to                    40 == 40                True
# !=                      not Equal to                40 != 50                True
# >                       Greater than                50 > 40                 True
# <                       less than                   50 < 40                 False
# >=                      Greater than or equal to    40 >= 40                True
# <=                      less than or equal to       40 <= 30                False

# if condition:
#     print("true")
#     print("hello")
# else:
#     print("false")

# age = int(input("Enter your age: "))
#
# if age >= 18:
#     print("You are old enough to vote!")
#     print("you ar3 inside if block")
# else:
#     print("not eligible")
#     print("you are inside else block")

# number = int(input("Enter a number: "))
# if number > 0:
#     print("you are inside if block")
#     print("Number is positive")
# elif number < 0:
#     print("you are inside another if block")
#     print("Number is negative")
# else:
#     print("you are outside if block")
#     print("Number is zero")

pin = input("Enter a pin: ")

if pin == "1234":
    print("Access granted")
else:
    print("Access denied")

username = input("Enter a username: ")

if username != "":
    print("username entered successfully")
else:
    print("username cannot be empty")

# A bank wants to verify a customer's withdrawal request.
#
# Write a Python program to accept the account balance and withdrawal amount
# from the user.
#
# Using if-else, check and display:
# 1. Whether the withdrawal amount is equal to the account balance (==).
# 2. Whether the withdrawal amount is different from ₹500 (!=).
# 3. Whether the withdrawal amount exceeds the account balance (>).
# 4. Whether the account balance is below ₹1,000 (<).
# 5. Whether the withdrawal amount meets the minimum withdrawal limit of ₹100 (>=).
# 6. Whether the withdrawal amount is within the account balance (<=).
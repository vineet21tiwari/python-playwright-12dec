# SCENARIO-7
# A birthday application wants to show the user their age next year.
# Your program must:
# a. Accept the current age using input().
# b. Convert the entered value into an integer.
# c. Calculate and display the age next year.
print("SCENARIO-7")
age = int(input("Enter user's current age: "))
age = age +1
print("Users age next year is", age)

# SCENARIO-8
# A simple calculator must add two whole numbers entered by a user.
# Your program must:
# a. Accept two numbers using input().
# b. Convert both values to integers.
# c. Store their sum in a new variable and display it.
print("SCENARIO-8")
number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))
sum = number1 + number2
print("Sum of number1 and number2 is",sum)

# SCENARIO-9
# A fitness centre needs to record measurements that may contain decimals.
# Your program must:
# a. Accept the user name, height in metres and weight in kilograms.
# b. Convert height and weight into float values.
# # c. Display the information with units and print both numeric data types.

print("SCENARIO-9")
username = input("Enter username: ")
height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))

print("user name is",username)
print("height is",height,type(height))
print("weight is",weight,type(weight))


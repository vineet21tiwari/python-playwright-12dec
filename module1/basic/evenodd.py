#Check Even or Odd with modulo operator
num = int(input("Enter a number num: "))
if num % 2 == 0:
    print(f"{num} is even. ")
else:
    print(f" {num} is odd. ")

#Even or odd with ampersand operator
num1 = int(input("Enter a number num1 : "))
if (num1 & 1) == 0:
    print(f"{num1} is even. ")
else:
    print(f"{num1} is odd. ")

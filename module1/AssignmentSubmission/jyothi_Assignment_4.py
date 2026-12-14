# SCENARIO-10
# A stationery shop wants to calculate the bill for one product.
# Your program must:
# a. Accept product name, unit price and quantity.
# b. Convert price to float and quantity to int.
# c. Calculate total price and display a labelled bill.
print("SCENARIO-10")
productName= input("Enter product name: ")
unitPrice =float(input("Enter unit price: "))
quantity= int(input("Enter quantity: "))
totalPrice = unitPrice * quantity
print("total bill is $",totalPrice)

# SCENARIO-11
# A teacher wants to calculate the average marks for three subjects.
# Your program must:
# a. Accept student name and marks in Maths, Science and English.
# b. Convert marks to float and calculate their total.
# c. Calculate average as total divided by 3. Print name, total and average.
print("SCENARIO-11")
name =input("Enter student name: ")
maths = float(input("Enter maths: "))
science = float(input("Enter science: "))
english = float(input("Enter english: "))
total = maths + science + english
average = total/3
print("Student Name:",name,"Total Marks:",total,"Average Marks:",average)

# SCENARIO-12
# A company needs a basic employee profile and annual salary summary.
# Your program must:
# a. Accept employee name, ID, department and monthly salary.
# b. Keep the ID as text and convert salary to float.
# c. Calculate annual salary as monthly salary multiplied by 12.
# d. Display a neatly formatted employee profile with both salary values.

print("SCENARIO-12")
employeeName= input("Enter employee name: ")
employeeId= input("Enter employee ID: ")
department= input("Enter department: ")
monthlySalary= float(input("Enter monthly salary: "))
annualSalary= (monthlySalary * 12)
print("Employee Profile")
print("Employee Name:",employeeName,"employee Id is ",employeeId)
print("And his Department is :",department)
print(employeeName, "has monthly salary",monthlySalary, "and his/her annual salary",annualSalary)
# A school wants a simple result calculator for three subjects, each marked out of 100.
# Take student name and marks in Maths, Science and English from the user.
# Calculate total marks out of 300.
# Calculate average marks using normal division / .
# Calculate percentage out of 300.
# Display average and percentage rounded to 2 decimal places.
# Also calculate how many more marks the student needs to reach a total of 270.
# Print a clean result summary.


# student_name = input("Enter Student Name: ")
# maths_marks = int(input("Enter Maths Marks: "))
# science_marks = int(input("Enter Science Marks: "))
# english_marks = int(input("Enter English Marks: "))
# total_marks = maths_marks + science_marks + english_marks
# print(total_marks)
# average_marks = total_marks / 3
# print(average_marks)
# percentage_marks = (total_marks/300) * 100
# print(percentage_marks)
# print("Rounded Average Marks: ",round(average_marks,2))
# print("Rounded Percentage Marks: ",round(percentage_marks,2))
# marks_needed = 270- total_marks
# print(marks_needed,"more marks the student needs to reach a total of 270")

# A family is buying rice, milk and cooking oil and wants a quick bill summary.
# Take price and quantity for rice, milk and cooking oil.
# Calculate the cost of each item using multiplication.
# Add all item costs to calculate the subtotal.
# Take a fixed discount amount from the user and subtract it.
# Add a delivery charge to calculate the final bill.
# Take the number of family members and calculate the equal cost per person.
# Round the per-person value to 2 decimal places.

rice_quantity = int(input("What's the quantity of the rice?"))
rice_price = float(input("What's the price of the rice?"))
milk_quantity = int(input("What's the quantity of the milk?"))
milk_price = float(input("What's the price of the milk?"))
oil_quantity = int(input("What's the quantity of the oil?"))
oil_price = float(input("What's the price of the oil?"))
rice_bill = rice_quantity * rice_price
milk_bill = milk_quantity * milk_price
oil_bill = oil_quantity * oil_price
print("rice_bill =", rice_bill)
print("milk_bill =", milk_bill)
print("oil_bill =", oil_bill)
total_items_cost = rice_bill + milk_bill + oil_bill
print("total_items_cost =", total_items_cost)
discount = int(input("What's the discount?"))
total_items_cost = total_items_cost-discount
print("total_items_cost after discount =", total_items_cost)
delivery_charge = int(input("What's the delivery charge?"))
total_items_cost = total_items_cost+delivery_charge
print("total_items_cost after delivery_charge =", total_items_cost)
total_family_members=int(input("What's the total number of family members?"))
total_items_cost_per_person = total_items_cost/total_family_members
print("total_items_cost_per_person =", total_items_cost_per_person)
print(round(total_items_cost_per_person,2))
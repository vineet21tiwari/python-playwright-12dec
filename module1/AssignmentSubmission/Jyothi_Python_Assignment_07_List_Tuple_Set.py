# Student Marks Dashboard
# SCENARIO
# A teacher stores one class's marks in a list and wants a quick performance summary.
# Your program must:
# a. Create marks = [78, 45, 91, 62, 38, 85] and print the complete list.
# b. Print the first, third and last marks using indexing.
# c. Calculate and print total marks and class average.
# d. Count how many students passed using 40 as the passing mark.
# e. Print the highest and lowest marks.
from itertools import count

# marks = [78, 45, 91, 62, 38, 85]
# print("Complete list of marks ", marks)
# print("first mark:", marks[0])
# print("third mark:", marks[2])
# print("last mark:", marks[-1])
# total_marks = sum(marks)
# print("total marks:", total_marks)
# class_average = total_marks / len(marks)
# print("class average =",class_average)
# pass_count = 0
# for mark in marks:
#     if mark > 40:
#         pass_count += 1
# print("Count of students passed using 40 as the passing mark ", pass_count)
#
# print("Highest mark:", max(marks))
# print("Lowest mark:", min(marks))


# Shopping Cart Editor
# SCENARIO
# An online shopping cart changes as the customer adds and removes products.
# Your program must:
# a. Start with cart = ["Laptop", "Mouse", "Keyboard"].
# b. Add "Monitor" at the end and insert "USB Hub" at index 1.
# c. Remove "Mouse" by value.
# d. Remove the last item using pop() and store the removed item in a variable.
# e. Print the removed item, final cart and total number of items.

cart = ["Laptop", "Mouse", "Keyboard"]
print("cart values", cart)
print("Add Monitor at the end", cart.append("Monitor"))
print("cart values", cart)
print("insert USB Hub at index 1", cart.insert(1, "USB"))
print("cart values", cart)
print("Remove Mouse by value", cart.remove("Mouse"))
print("cart values", cart)
removed_item = cart.pop()
print("Remove the last item using pop() and store the removed item in a variable.",removed_item)
print("Final cart:", cart)
print("Total number of items:", len(cart))



# Student Roster Inspector
# Your program must:
# a. Create a list containing five student names and print the complete list.
# b. Print the first, third and last student using indexing.
# c. Print the second-last student using negative indexing.
# d. Print the total number of students using len().
# e. Replace the second student with a new name and print the updated list.

# student_names = ["john","oliver","james","scott","david"]
# print("student_names list is ",student_names)
# print("first student =",student_names[0])
# print("third student =",student_names[2])
# print("last student =",student_names[4])
# #last student can be printed using student_names[4] or student_names[-1]
# print("Second last student =",student_names[-2])
# print("total number of students =",len(student_names))
# student_names[1]="mary"
# print("updated student_names list =",student_names)

# Weekly Sales Slice
# SCENARIO
# A shop stores sales for seven days in a list. The manager wants different views of the same weekly data.
# Your program must:
# a. Create a list with seven daily sales values.
# b. Print the first three days using slicing.
# c. Print everything from index 3 to the end using an omitted stop value.
# d. Print every second sales value using step 2.
# e. Print the complete list in reverse using slicing.

weekly_sales = [10,20,30,40,50,60,70]
print("First three days:", weekly_sales[:3])
print("From index 3 to end:", weekly_sales[3:])
print("Every second sales value:", weekly_sales[::2])
print("Reversed sales:", weekly_sales[::-1])




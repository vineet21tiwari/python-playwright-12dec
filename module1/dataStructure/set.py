# # set : it is unordered collection of unique elements , { }
#
# a = {}   # this is empty dictionary
# a1 = set() # this is empty set
#
# print(type(a))
# print(type(a1))
#
# numbers = {10,20,30}
# numbers.add(40)
# print(numbers)
# numbers.update([50,60,70,10,20])
# print(numbers)
#
# # print(numbers[1]) # elements cannot be accessed using index
# numbers.remove(10)
# print(numbers)
# numbers.clear()
# print(numbers)
#
# a = {10,20,30,40}
# b = {30,40,50,60}
#
# #union
# print(a.union(b))
# print(a | b)
#
# #intersection
# print(a.intersection(b))
# print(a & b)
#
# # a - b : elements present in a but not in b
# #set difference
# print(a.difference(b))
# print(a - b)
# print(b.difference(a))
# print(b - a)
#
# #symmetric difference
# print(a.symmetric_difference(b))
# print(a ^ b)

# a1 = {10,20}
# b1 = {10,20,30,40}
# c1 = {50,60}
#
# print(a1.issubset(b1))

# #remove duplicate from the list
# numbers = [10,20,10,30,40,20,50]
# print(numbers)
# unique_elements = set(numbers)
# print(unique_elements)
# numbers = list(unique_elements)
# print(numbers)

# An e-commerce company maintains two sets of customer IDs representing customers
# who purchased products during two different sales.
# diwali_sale = {101, 102, 103, 104, 105}
# new_year_sale = {103, 104, 105, 106, 107}
#
#
# Write a Python program to find:
# 1. All unique customers who purchased during either sale. (Union)
# 2. Customers who purchased during both sales. (Intersection)
# 3. Customers who purchased during Diwali but not during New Year. (Difference)
# 4. Customers who purchased during exactly one sale, but not both. (Symmetric Difference)
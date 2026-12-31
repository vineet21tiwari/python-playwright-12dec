# # list : ordered collection of elements(of any type) , also allows duplicates , []
#
# # list = [] # empty list
# list1 = [1,2,3,"hello",True, 45.34,"hello"]
# list2 = list((1,2,3,"hello",True, 45.34,"hello"))
# print(list1)
# print(list2)
# print(len(list1))
# print(list1[1])
# print(list1[-1])
# print(list1[-2])
#
# print(list1.index("hello"))
# print(list1.count("hello"))
#

numbers = [10,20,30,40,90,50]
print(numbers)
numbers.append(60)
print(numbers)
numbers.extend([70,80,90])
print(numbers)
numbers.insert(1,15)
print(numbers)

numbers[2] = -20
print(numbers)
numbers.remove(90)  # remove by value
print(numbers)
numbers.pop(2)   # remove by index position
print(numbers)
# numbers.clear()
# print(numbers)

# for adding
# append() ---------> to add single element
# extend(take list as input) ---------> to add multiple elements

# for removing elements
# remove() ---------> remove by value
# pop()   ----------> remove by index position
# delete() ---------> remove by giving range or slicing
# clear()-----------> remove all elements

# for searching and counting
#index()
print(numbers.index(70))
#count()
print(numbers.count(70))
print("-------------another list numbers2---------------")
#sorting and reversing
numbers2 = [2,45,98,12,87,10,122,435,65]
print(numbers2)
numbers2.reverse() # to reverse
print(numbers2)

numbers2.sort() # ascending order
print(numbers2)
numbers2.sort(reverse=True) # descending
print(numbers2)

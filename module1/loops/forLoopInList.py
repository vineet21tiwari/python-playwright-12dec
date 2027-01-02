# numbers = [1,2,3,4,5,6,7,8,9]
#
# print(numbers[0])
# print(numbers[1])
# print(numbers[2])
#
# print(len(numbers))
#
# # last element position in list : len(numbers) - 1
#
# for i in range(0,len(numbers)):
#     print(numbers[i]  ,  end = " ")
# print()
#
# for i in numbers:
#     print(i, end = " ")

list = []

for i in range(1,11):
    list.append(i)


print(list)
for i in range(len(list)):
    list[i] = list[i]**2
print(list)

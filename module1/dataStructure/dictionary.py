# # # dictionary : a collection of elements stored in key-value pairs
# #
# # employee = {}
# # employee1 = {
# #     "id" : 101,
# #     "name" : "John",
# #     "salary" : 50000,
# #     "department" : "Software Engineering"
# # }
# #
# # print(employee1)
# # print(type(employee1))
# # list1 = [100,200,300,400]
# employee_list = [{
#     "id" : 101,
#     "name" : "John",
#     "salary" : 50000,
#     "department" : "Software Engineering"
#     },
#     {
#         "id": 102,
#         "name": "Martin",
#         "salary": 60000,
#         "department": "quality Engineering",
#         "id": 103
#     },
#     {
#         "id": 102,
#         "name": "Martin",
#         "salary": 60000,
#         "department": "quality Engineering"
#     }
# ]
# # print(employee_list[1]["name"])
# #
#
# employee = {
#     "id":1,
#     "name":"John",
#     "name":"Amit"
# }
# print(employee)
# # print(employee["age"])
# print(employee.get("age"))
# employee["name"] = "rick"
# print(employee)
#
# employee.update({
#     "age":20,
#     "salary":50000,
#     "department":"Software Engineering"
# })
# print(employee)
# print(employee_list[1].get("name"))
#
# print(employee.keys())
# print(employee.values())
# print(employee.items()) # this will give list of tuples(key-value pair)
# print(len(employee))
#
# print("name" in employee)
# print("address" in employee)

student = {
    "id": 101,
    "name" : "Rahul",
    "marks" : [85,90,75,95,80]
    # "count" :
}
# 1 . due to correction the third subject's marks have been changes from 75 to 82
# ,update the marks
student["marks"][2] = 82
print(student)

# 2.  count how many subjects the student scored above 80 marks , store this count in
# the same dictionary and return.

count = 0
list = student["marks"]
print(list)

for i in list:
    if i > 80:
        count += 1

student["count"] = count
print(student)


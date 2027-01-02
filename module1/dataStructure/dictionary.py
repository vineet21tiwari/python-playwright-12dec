# # dictionary : a collection of elements stored in key-value pairs
#
# employee = {}
# employee1 = {
#     "id" : 101,
#     "name" : "John",
#     "salary" : 50000,
#     "department" : "Software Engineering"
# }
#
# print(employee1)
# print(type(employee1))
# list1 = [100,200,300,400]
employee_list = [{
    "id" : 101,
    "name" : "John",
    "salary" : 50000,
    "department" : "Software Engineering"
    },
    {
        "id": 102,
        "name": "Martin",
        "salary": 60000,
        "department": "quality Engineering",
        "id": 103
    },
    {
        "id": 102,
        "name": "Martin",
        "salary": 60000,
        "department": "quality Engineering"
    }
]
# print(employee_list[1]["name"])
#

employee = {
    "id":1,
    "name":"John",
    "name":"Amit"
}
print(employee)
# print(employee["age"])
print(employee.get("age"))
employee["name"] = "rick"
print(employee)

employee.update({
    "age":20,
    "salary":50000,
    "department":"Software Engineering"
})
print(employee)
print(employee_list[1].get("name"))

print(employee.keys())
print(employee.values())
print(employee.items()) # this will give list of tuples(key-value pair)
print(len(employee))
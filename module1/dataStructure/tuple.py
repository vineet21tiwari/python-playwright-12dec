# tuple : ordered collection of elements that cannot be modified, it is immutable , ()

tuple = ()

tuple1 = (10,20,30,40)
print(tuple1)
tuple3 = (10,"hello", True,45.5)
print(tuple3[1])
# tuple3[1] = 100  cannot modified tuple data
number = (10,20,30,20,40,50)
print(number.count(20))
print(number.index(30))

print(len(number))
print(max(number))
print(min(number))
print(sum(number))
print(sorted(number))
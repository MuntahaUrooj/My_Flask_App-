# ex:1
square = lambda x: x ** 5
print(square(2))

# ex:2
add = lambda x , y : x + y
print(add(3,7))

# ex:3
divide = lambda x : "even" if x %2 == 0 else "Odd"
print(divide(4))

# ex:map
numbers= [ 2,3,4,5,7,8,9]
square = list(map(lambda x:x ** 2, numbers))
print (square)

# ex:filter
numbers= [ 2,3,4,5,7,8,9]
square = list(filter(lambda x:  x > 7, numbers))
print (square)
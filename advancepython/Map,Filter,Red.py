from functools import reduce

# MAP
numbers=[12,34,56,44,67,78,45,54,32,13]
# def square(x):
#     return x*x
# newNum = list(map(square, numbers)) 
newNum = list (map(lambda x:x*x ,numbers)) 
print(newNum)

#filter
# def greater_number(x):
#     if x > 14:
#         return True
#     else :
#         return False
a=[1,3,23,45,11,16,2,100]
new2=list(filter(lambda x : x>12, a))
print(new2)    

# Reduce

list=[1,2,3,4,5,6,7]
# [3,3,4,5,6,7]
# [6,4,5,6,7]
# [10,5,6,7]
# [15,6,7]
# [21,7]
# [28]
def func(a,b):
    return a+b

c= reduce(func,list)
print(c)
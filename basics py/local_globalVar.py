x=35 #global variable
z=89
def my_fun():
    # global x
    x=65
    print(x) #local variable
    
    
    global z
    z = 100

my_fun()
print(x)  
print(z)

def nums(a,b):
    c= a+b
    return c
print(nums(2,4))
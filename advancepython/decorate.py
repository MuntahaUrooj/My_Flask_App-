def func1(para):
    para()
def sayHello():
    print("hello everyone")

func1(sayHello)        

print("____________________________")

# decorator
def func1(para):
    def say_hello():
        print("hi maga")
        para()
        print("bye maga")
    return say_hello

@func1            #remobe @func1
def myfunc():         #my_func = func1(my_func)
    print("im there")        
myfunc()   

# reuseable
@func1
def myfunc():
    print("how r u")       
myfunc()

print("--------------------")

def decoration(wall):
    def celebration(fun):
        def birthday(enjoy):
            for i in range (wall):
                fun(enjoy)
        return birthday
    return celebration

@decoration(7)
def  myBirthday(enjoy):  #myBirthday = decoration(7)(myBirthday)

  print(f"hi my {enjoy}")

myBirthday("friends")
  



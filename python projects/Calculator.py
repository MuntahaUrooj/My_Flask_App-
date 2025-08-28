try:
   a = int(input("Enter a first number: "))
   b = int(input("Enter a second number: "))

   print("What do you want to calculate \n Adding(+),\n Subtracting(-),\n Mutiplying(*),\nor Divinding(/)")
   
       
   o= input ("enter an opertaion: ")
   match o:
    case("+"):
        print(f"the result is {a+b}")
    case("-"):
        print(f"the result is {a-b}")
    case("/"):
        
        if b!=0:
           print("Cannot divide by zero!")
        elif a!=0 :
           print("Cannot divide by zero!")             
        else:
            print(f"the result is {a/b}") 

    case("*"):
        print(f"the result is {a*b}")      
 
except Exception as e:

 print("Enter a valid value of a and b")
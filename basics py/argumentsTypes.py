# positional arguments
 #Definition: Passed in the order of parameters defined in the function. 
def data(name , age):
    print("aalci", 12)


  
#    Keyword Arguments
#Definition: Passed with explicit parameter names (order doesn’t matter).\
def greet(age=25, name="Alice"):  # Same output as above
 print(age, name)





#  Default Arguments 
#  Parameters with predefined values (used if no argument is passed).
def greet(name, age=30):  # Default age=30
    print(f"Hello {name}, you are {age} years old.")

greet("Bob")  # "Hello Bob, you are 30 years old."
greet("Bob", 40)  # Overrides default: "Hello Bob, you are 40 years old."
# Note: Default parameters must be defined after non-default ones 
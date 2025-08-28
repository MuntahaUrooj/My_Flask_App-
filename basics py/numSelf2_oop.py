class  Employee:
    company= "google"

    def getSalary(self):
        print(f"Employee salary {self.salary} and company name is {self.company}")#self is used for self.company or salary
        
    # add argument
    def getSalary1(self,signature):
        print(f"Employee salary {self.salary} and company name is {self.company}\n{signature}")#self is used for self.company or salary 

    @staticmethod
    def greet(): # without self using stataic method
        print("good morning madam")

harry = Employee ()
harry.salary = 100
harry.getSalary () #Employee.getsalary(harry)
harry.getSalary1("thanks") #Employee.getsalary(harry)

harry.greet () #Employee.greet()


  

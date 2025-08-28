class  Employee:
    company = "google"

    def getInfo(self):
        print(" I am a Employee")


class Programmer: 
    company="youtube"    
    def data(self):
        print(" I am a Programmer")

    def getInfo(self):
        print(" I am a Employee")    

class internee(Employee, Programmer):#(programer,employee)output:youtube
     level= 1  

     def beginer(self):      
        self.level = self.level+1
        print("i m beginer level")

    #  def getInfo(self):
    #     print(" I am a internee")    

e= Employee()
p=Programmer()
i=internee()

i.beginer()  
print(i.company)  
i.getInfo()    

# job class pehly likhogi jesy Emplyee , progremmer or programer or Employee wohi phly print hogi chli me b yani (internee)
class  Employee:
    company = "google"

    def getInfo(self):
        print(" I am a Employee")


class Programmer(Employee): 
    company="youtube"    
    def data(self):
        print(" I am a Programmer")

    def getInfo(self):
        print(" I am a Employee")    

e= Employee()
p=Programmer()        

e.getInfo()
# p.getInfo()
print(p.company)
p.data()

# ALSO WE CAN SYA SINGLE INHERITENCE
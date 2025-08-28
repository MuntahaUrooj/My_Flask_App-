class employee:
    company = "Dell"

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def data (self):
        info = (f"his name is {self.name } and his salary is {self.salary}")
        print(info)
    
    @staticmethod
    def sum(a,b):
        return a+b
    
    @classmethod
    def comp(cls,new_comp):
      cls.comp= new_comp
    
        




e1 = employee("jone", 45000)
e2  = employee("kack", 20000)
#staticmethod
e1.data()
e2.data()
print(e1.sum(2,8))
#classmethod
print(e1.company)  # Output: HP
      
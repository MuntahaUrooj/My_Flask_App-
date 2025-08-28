class Employee:
    company="google"

    def __init__(self, name, department, location, programmingLanguage):
     self.name = name
     self.department = department
     self.programmingLanguage = programmingLanguage
     self.location = location

    def getDetails(self):
      print(f"Employee name is {self.name} and works department name is {self.department}. Location is {self.location} and uses programming language is {self.programmingLanguage} ")

ali = Employee("Ali","IT","on-site","python")
ali.getDetails()
     
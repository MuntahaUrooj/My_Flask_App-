class info:
    def __init__(self, name, animal):
        self.name = name
        self.animal = animal
    def __str__(self):
        return f"name :{self.name} and animal: {self.animal}"
    def __repr__(self):
        return f"name is  :{self.name}\nanimal: is {self.animal}"
    def __len__(self):
        return len(self.name)



i= info("maham","cat")
print(i.name, i.animal)
print(str(i)) 
print(repr(i))
print(len(i))       
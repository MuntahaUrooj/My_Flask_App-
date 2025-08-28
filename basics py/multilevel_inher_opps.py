
# Multilevel inheritance


# Grandparent Class (Base Class)
class Animal:
    def speak(self):
        print("animal is dog")

# Parent Class (Derived from Animal)
class Dog(Animal):

    def bark(self):
        print("the dog is barking")

# Child Class (Derived from Dog)
class bullDog(Dog):
    
    def bite(self):
        print("bulldog is biting")


b = bullDog()
b.bark()
b.bite()
b.speak()




# ANOTHER EXAMPLE
class  grandMother:
    country = "Pakistan"
    
    def city (self):
        print("she is belongs to Hyderabaad")
    def Address(self):
        print("Malir")

class mother(grandMother):
    country = "Turkey"

    def city (self):
        print("She is belongs to estanmbol")
    def Address(self):
        print("resturant")

class child(mother) :
    country = "India"
    
    def city(self):
        print("he is belongs to mumbai")
    def Address(self):
        print("meera road")

g = grandMother()
g.city()

m= mother()
m.city()

c= child()
c.Address()

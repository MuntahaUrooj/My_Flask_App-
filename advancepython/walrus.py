import random

# foods = list()
# while True:
#     food = input("what is favourite food: ")
#     if food == "quit":
#       break
#     foods.append(food)

# Walrus method
# Dishes = list()
# while (food:= input("Would you like to eat: ")) !="quit":
#   Dishes.append(food)


  # 2 eg

# secret = random.randint(1,10)
# while (guess:= int(input("Enter a valid value: "))) != secret:
#     print("something is going wrong")
# print("yes u r right")  

# eg 4
colors = []
while (color := input("Enter your favorite color : ")) != "quit":
    colors.append(color)

print("🎨 Your favorite colors are:", colors)

import math
import random

print(f"sqrt(49) : {math.sqrt(49)}")
print(f"ceil(4.3) : {math.ceil(4.3)}")
print(f"pi : {math.pi}")

#Random randint
print("Random integers (1-10):")
for _ in range(5):
    print(f" {random.randint(1, 10)}")

#Random choice from a list

states = ["Rivers", "Ebonyi","Oyo", "Ondo", "Anambra"]
print(f"Random city: {random.choice(states)}")

#Shuffle a list in place

marks = [56, 75, 98, 35, 45, 90, 23, 34]
random.shuffle(marks)
print(f"Shuffled : {marks}")



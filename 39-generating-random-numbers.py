import random

for i in range(3):
#generating random numbers between the range of 0-1. by default.
    print(random.random())

#Generating random numbers between the range of 10-20
    print(random.randint(10, 20))

#Randomly picking a teamleader from a list
members = ['Sudarsan', 'Sid', 'Chelsea', 'Bhandari']
leader = random.choice(members)
print(leader)

class Dice:
    def roll(self):
        first = random.randint(1, 6)
        second = random.randint(1, 6)
        return first, second


dice = Dice()
print(dice.roll())
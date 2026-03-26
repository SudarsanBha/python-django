# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
        

#     def move(self):
#         print("move")
    

# point1 = Point(10, 20)
# print(point1.x)
# print(point1.y)

# point1.x = 11
# print(point1.x)



#Define a new type Person.
# Person obaject will have name attribute and talk() method.

# class Person:
#     def __init__(self, name):
#         self.name = name


#     def talk(self):
#         print("talk")


# person = Person("Sudarsan")
# print(person.name)
# person.talk()

class Person:
    def __init__(self, name):
        self.name = name


    def talk(self):
        print(f"Hi, My name is {self.name}")


person1 = Person("Sudarsan Bhandari")
print(person1.name)
person1.talk()

person2 = Person("Sid Chelsea")
print(person2.name)
person2.talk()
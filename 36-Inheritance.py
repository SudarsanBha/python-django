class Mammel:
    def walk(self):
        print("gudhuchuk dhudhuchuk")


    def speak(self):
        print("Maew")

class Dog(Mammel):
    def bark(self):
        print("vyau vyaus")


class Cat(Mammel):
    def jump(self):
        print("5 meters")


dog1 = Dog()
dog1.walk()
dog1.bark()

cat1 = Cat()
cat1.speak()
cat1.jump()
class Point:
    def move(self):
        print("move")
    

    def draw(self):
        print("draw")

    
point1 = Point()
point1.move()
point1.draw()

point1.x = 10
point1.y = 20
print(point1.x)
print(point1.y)

point2 = Point()
point2.x = 30
print(point2.x)
print(point2.y)
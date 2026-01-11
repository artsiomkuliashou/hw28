import math

class Circle:
  def __init__(self, radius, color):
    self.radius = float(radius)
    self.color = color

  def area(self):
    return math.pi * (self.radius ** 2)

  def perimeter(self):
    return 2 * math.pi * self.radius

circle1 = Circle("4", "green")
circle2 = Circle("10", "red")

print (f"color circle1 - {circle1.color}")
print (f"area circle1: {circle1.area()}")
print (f"perimeter circle1 : {circle1.perimeter()}")
print (f"color circle2 - {circle2.color}")
print (f"area circle2: {circle2.area()}")
print (f"perimter circle2: {circle2.perimeter()}")

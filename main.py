from point import Point
from circle import Circle
from cylinder import Cylinder
p1=Point(1,2)
p2=Point(4,6)
print(p1+p2)
print(p1*3)
print(p1.distance_to(p2))
#c=Circle(-1)
c=Circle(3)
print(c.get_area())
c2=Cylinder(3,5)
print(c2.get_area())
print(c2.get_volume())

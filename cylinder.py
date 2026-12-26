from circle import Circle
from math import pi
class Cylinder(Circle):
    def __init__(self, radius=1.0,height=1.0):
        super().__init__(radius) # passing the i/p value of radius to super 
        self.height=height
    def get_area(self):
        return 2*pi*self.radius*(self.radius+self.height)
    def get_volume(self):
        return super().get_area()*self.height #using super does not overrides rahter uses parent class method
    
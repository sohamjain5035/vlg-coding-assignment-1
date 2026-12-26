from math import pi
class Circle:
    def __init__(self, radius=1.0):
        self.radius=radius  # self.radius=5 calls the setter radius(self,value=5)and _radius is created a new attrcibute for first time

    @property
    def radius(self):
        return self._radius
    @radius.setter
    def radius(self,value):
        if value<0:
            raise ValueError('Radius can not be neg')
        self._radius=value 
    def get_area(self):
        return pi*self._radius**2
    def __str__(self):
        return f'Circle(radius={self._radius})'
    

        
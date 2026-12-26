
class Point:
    def __init__(self, x=0,y=0):
        self.x=x
        self.y=y
    def __str__(self):
        
        return f'({self.x}, {self.y})'
    def __add__(self, second):
        p3=Point(self.x+second.x, self.y+second.y)
        return p3
    def __mul__(self,k):
        p3=Point(k*self.x,k*self.y)
        return p3
    def distance_to(self,other):
        return ( (self.x-other.x)**2+(self.y-other.y)**2)**0.5
    

        
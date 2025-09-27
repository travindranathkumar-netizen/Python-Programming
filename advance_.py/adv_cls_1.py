#cities=["venice","tokyo","delh","dubai","chennai","bengaluru","sao paul","munich"]  [__init__ means(initialization)]

class Rectangle:
    def __init__(self,length,breadth):

        self.length = length
        self.breadth = breadth

    def getlength(self):
        return self.length
    def getbreadth(self):
        return self.breadth
    def areaRect(self):
         return self.length*self.breadth
    
my_Rectangle = Rectangle(10,10)
oth_rectangle = Rectangle(5,5)
 
a = my_Rectangle.areaRect()
print(a)
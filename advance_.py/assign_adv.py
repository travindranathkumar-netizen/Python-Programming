#create a point (.) x y coordinates and methods to show to x y values 
# class point:
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#     def getx(self):
#         return self.x
#     def gety(self):
#         return self.y
#     def val(self):
#         return  "x",self.x,"y",self.y
# my_point= point(15,5)
# oth_point= point(13,3)

# a = my_point.val()

# print(a)



class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def distance(self,oth_point):

        return ((oth_point.x - self.x)**2 + (oth_point.y - self.y)**2)**0.5

p1 = point(1,2)
p2 = point(3,5)

print(p1.distance(p2))

import shapely

v = shapely.point(1,2)
u = shapely.point(3,5)

print(v.distance(u))
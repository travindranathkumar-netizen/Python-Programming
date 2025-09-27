# a=0
# while a<10:
#     print("welcome to the portal",a)
#     a = a + 1

#1.write a program to store the odd numbers from 0-100
a=0
b=[]
while a<=100:
    if(a%2!=0):
        b.append(a)
        a=a+1
    else:
        a=a+1    
print(b)

a=0
b=[]
while a<=100:
    if(a%2==0):
        b.append(a)
        a=a+1
    else:
        a=a+1    
print(b)

#2.{2:4,4:16,6:36......100:}

a=1
sq_pair={}
while a<=100:
    if(a%2==0):
    sq_pair[a] =a**2
a=a+1
print(b)



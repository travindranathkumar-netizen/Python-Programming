# letter_=['A','B','C','D','E','F','G','H']
# for i in letter_:
#     print(i)

# for i in range(10):
#     print(i)
    

#1.write  a python function which takes input of a number and calculates the sum till that point..

# n=int(input("Enter the value"))
# sum=0
# for i in range(n+1):
#     sum=sum+i 
# print(sum)

# for i in range(1,10):
#     print(i)

#1.# l1=[1,2,5,7,10]
# l2=[8,12,9,20,50]

# l1=[1,2,5,7,10]
# l2=[8,12,9,20,50]
# sum=[]
# l=l1.__len__
# for i in range(5):
#     sum.append(l1[i]+l2[i])
# print(sum)

#3. input="MISSISSIPPI"

letters="MISSISSIPPI"
count={}
l1=letters("MISSISSIPPI")
for alphabet in l1:
    count[alphabet]=l1.count(alphabet)

print(count)




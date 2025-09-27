# squares=[]
# for num in range(1, 51):
#         squares.append(num**2)
# print(squares)

# squares ={}
# for i in range(20):
#     squares[i]= i**2
# print(squares)

# sq_dict={num : num**2 for num in range (20)}
# print(sq_dict)

# cities=["venice","tokyo","dubai"]

# upper=[]
# lower=[]
# for i in cities:
#     upper.append(i.upper())
#     lower.append(i.lower())
# print(upper)
# print(lower)

# upper_1=[i.upper() for i in cities]
# print(upper_1)

# ones_1=[100 for i in range (20)]
# print(ones_1)

# ones_1={i:0 for i in range(20)}
# print(ones_1)

# even_sqares=[]
# print([x**2 for x in range (20)if x%2==0])
# print(even_sqares)


# input=[[10,20,30],50,[20,10],[20]]
# output=[10,20,30,50,20,10,20]

input=[[10,20,30],50,[20,10],[20]]
output=[]
for i in input:
    if type(i)==list:
        for j in i:
            output.append(j)
    else:
            output.append(i)

print(output)
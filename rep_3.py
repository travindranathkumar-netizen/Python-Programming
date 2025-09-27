#4.letters[A,B,C,D,E,F,G,H]
letters=["A","B","C","D","E","F","G","H"]
even_index=[]
odd_index=[]
a=0
while a<8:
    if a%2==0:
        even_index.append(letters[a])
    else:
        odd_index.append(letters[a])
    a=a+1
print(even_index,odd_index)
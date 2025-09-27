suv_1={'EMP_5','EMP_1','EMP_3'}
SUV_2={'EMP_1','EMP_4','EMP_6'}
print(suv_1.union(SUV_2))#union
print(suv_1.intersection(SUV_2))#intersection
print(suv_1.isdisjoint(SUV_2))#check disjoint or not
print(suv_1.issubset(SUV_2))#checks if sub set or not
print(suv_1.issuperset(SUV_2))#checks if super set or not
print(suv_1.symmetric_difference(SUV_2))#not common

print(list(suv_1))
print(list(SUV_2))
print(SUV_2^suv_1)
print(SUV_2-suv_1)
print(SUV_2|suv_1)
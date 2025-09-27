#input=["dog","f","horn","fight"]
#output={"dog":3,"f":1,"horn":4,"fight":5}

# input=["dog","f","horn","fight"]
# c={}
# for i in ["dog","f","horn","fight"]:
#     c[i]=len(i)
# print(c)

print({i:len(i)for i in ["dog","f","horn","fight"]})
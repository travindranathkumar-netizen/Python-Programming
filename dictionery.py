data ={'travindranathkumar@gmail.com':"ravi1234",'maligerenu@gmail.com':"renu1234"}
user = input("enter the mail id:")
password = input("enter the password:")
if  data.get(user)==None:
    print('the user details does not exist')
    x=input("Do you want to sign up : ")
    if(x=="yes"):
        newid=input("Enter the username")
        newpwd=input("Enter the poassword")
        data[newid]=newpwd
        print(data)
    else:
        print("Exited succesfully")

else:
    print('your details are present')
    print(data.get(user))
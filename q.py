#write withdraw()return avaialable balance after withdraw if withdraw  aount is +ve raise value error 
#use try except to handle error 

def withdraw(amount,balance):
   if amount<0:
       raise ValueError("invalid amount")
   elif amount>balance:
       raise ValueError("more than amount")
   else:
       balance=balance-amount
       print("balance is: ",balance)

withdraw(int(input("enter the amount")),balance=10000)
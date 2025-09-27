# customers
# bank 
# account

class Bank :
 def __init__(self):
    self.customers =[]
    self.account = []

def addcustomers (self,  customers_list):
     self.customers.append (customers_list)
     print("customers are added to the Bank")

def addaccount (self,account_list):
     self.account.append(account_list)
     print("accounts are added to the Bank")

class customer :
   def __init__(self,id,name,):
       self.id=id
       self.name = name 
       self.accounts = []
 
   def openAccount (self,initial_deposit,bank):
      new_acc = account(len(bank.accounts)+1,self,initial_deposit)
      self.accounts.append(new_acc)
      print(f'Account opened with account number {new_acc.acc_no} and balance {new_acc.balance}')

      
class account :
   def __init__(self,acc_no,custoer,initial_deposit):
      self.acc_no = acc_no
      self.customer = customer
      self.balance= initial_deposit
      
   def deposit (self,amount):
        self.balance+= amount
        print(f'deposited {amount}.New balance is {self.balance}')

   def withdraw(self,amount):
    if amount > self.balance:
      print("Insufficient funds")
    else:
      self.balance -= amount
      print(f'Withdraw {amount}.New balance is{self.balance}')

   def getinfo(self):
         

    class bankApp:
     bank = Bank()

    c1= customer(1,"ravindranath")
    c2= customer(2,"renuka")
    Bank.addcustomers([c1,c2])

    c1.openAccount(10000,Bank)
    c2.openAccount(5000,Bank)

    acc1 =c1.accounts[0]
    acc2 =c2.accounts[0]

    acc1.deposit (1000)
    acc1.withdraw (500)

    acc2.deposit (500)
    acc2.withdraw(1000)

    acc1.getinfo()
    acc2.getinfo()
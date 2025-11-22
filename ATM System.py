# Problem Statement:
# Create a Python program to simulate a simple ATM system using Object-Oriented Programming.

class ATM():
    def __init__(self, a, p, b = 0 ):
        self.account_holder = a
        self.pin = p
        self.balance = b

    def check_balance(self,entered_pin ):
        if entered_pin == self.pin:
            print("******************** ACCOUNT BALANCE OF ", self.account_holder,self.balance ,"**************************")
        else:
            print("************** INCORRECT PIN *********************")

    def deposit(self, amount,entered_pin):
            if entered_pin == self.pin:
                self.balance +=amount
                print("********************* ACCOUNT BALANCE OF", self.account_holder,self.balance ,"********************")
            else:
                print("******* INCORRECT PIN *********")

    def withdraw(self, amount, entered_pin ):
        if entered_pin == self.pin:
            if self.balance >= amount :

                self.balance -= amount
                print("********** ACCOUNT BALANCE OF", self.account_holder,self.balance ,"************")

            else:
                print("********** INSUFFICIENT BALANCE **********")
        else:
            print("******** INCORRECT PIN ***********")

    def change_pin(self,new_pin):
        if self.pin == new_pin:
            print("******* SAME PIN ENTERED *********")
        else:
            self.pin  = new_pin
            print("********* PIN CHANGED *********")

# enter account holder details
a_holder = input("Enter your account holder ")
pin = int(input("Enter your pin "))
amount = int(input("Enter your amount "))
a1 = ATM(a_holder, pin, amount)


while True:

    i =int(input("Dear customer, Please select Transaction \n 1. Check Balance \n 2. Deposit \n 3. Withdraw \n 4.change pin \n 5. Exit \n"))
    if i == 1:
        p = int(input("Please Enter your Pin "))
        a1.check_balance(p)
    elif i==2:
        a = int(input("Please Enter Amount "))
        p = int(input("Please Enter your Pin "))
        a1.deposit(a,p)
    elif i == 3:
        a = int(input("Please Enter Amount "))
        p = int(input("Please Enter Your Pin "))
        a1.withdraw(a,p)
    elif i == 4:
        p = int(input("Please Enter New Pin"))
        a1.change_pin( p )
    elif i== 5:
        print("THANK YOU FOR USING ATM")
        break
    else:
        print("Invalid Choice")



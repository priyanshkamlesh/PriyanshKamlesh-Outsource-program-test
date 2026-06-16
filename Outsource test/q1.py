""""Create a class BankAccount with: (4 Marks)
• Private variable __balance = 10000
• Method deposit(amount) → add to balance and print new balance
• Method withdraw(amount) → if amount > balance print 'Insufficient!', else deduct
• Method get_balance() → print current balance
Create 2 objects and perform deposit and withdraw operations on both."""

class BankAccount:
    def balance(self):
        self.__balance = 10000

    def deposit(self,amount):
        self.__balance = self.__balance + amount
        print(f"Balance : {self.__balance}")
    
    def withdrawal(self,amount):
        if amount > self.__balance:
            print("Insufficient balance!!!!!!!")
        else :
            self.__balance = self.__balance - amount
            print("Withdrawal Successfully!!!")
    def get_balance(self):
        print(self.__balance)

#objeect
ba = BankAccount()
ba.balance()
ba.deposit(10000)
ba.withdrawal(200)
ba.get_balance()
#Bank AccountSimulation
class BankAccount:
    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance
    
    #Deposit Money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New Balance: ${self.balance}")
        else:
            print("Invalid deposit amount. Amount must be greater than 0.")

    #Withdraw Money
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew ${amount}. New Balance: ${self.balance}")
        else:
            print("Invalid withdrawal amount or insufficient funds.")

    #Check Balance
    def check_balance(self):
        print(f"Account balance for ${self.account_holder} : ${self.balance}")

#Main Program
accounts = {}

def create_account():
    name = input("Enter account holder's name:")
    initial_deposit = float(input("Enter initial Deposit Amount: "))
    account = BankAccount(name, initial_deposit)
    accounts[name] =  account
    print("Account created successfully!")

def access_account():
    name = input("Enter your name:").strip()
    if name in accounts:
        account = accounts[name]
        while True:
            print("\n---- Menu --")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Show Details")
            print("4. Exit")
            choice = input("Enter your choice(1-4): ")
            if choice == '1':
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            elif choice == '2':
                amount = float(input("Enter withdrawl amount: "))
                account.withdraw(amount)
            elif choice == '3':
                account.check_balance()
            elif choice == '4':
                print("Exiting account menu")
                break
            else:
                print("Invalid choice. Please select a valid option.")
    else:
        print("Acount not found. Please create a account first.")

#Main Menu
while True:
    print("\n-- Bank Account Simulator ---")
    print("1.Create Account")
    print("2. Access Account")
    print("3. Exit")
    choice = input("Enter your choice(1-3):")
    print(accounts)
    if choice == '1':
        create_account()
    elif choice == '2':
        access_account()
    elif choice == '3':
        print("Exiting the program. GoodBye!")
        break
    else:
        print("Invalid choice.Please select a valid option.")


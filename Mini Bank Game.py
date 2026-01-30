class Bank_Account:
    def __init__(self, name, balance = 0):
        self.name = name
        self.balance = balance 

    def deposit(self, amount):
        self.balance += amount
        print(f"Hello {self.name}, you have deposited ${amount}. Your new balance is ${self.balance}.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("You have insufficient funds for this withdrawal.")
        else:
            self.balance -= amount
            print(f"Hello {self.name}, you have withdrawn ${amount}. Your new balance is ${self.balance}.")

    def check_balance(self):
        print(f"Hello {self.name}, your current balance is ${self.balance}.")

def main():
        name = input("Enter your name: ")
        account = Bank_Account(name)
        while True:
            print("Options: \n")
            print("1. Deposit\n")
            print("2. Withdraw\n")
            print("3. Check Balance\n")
            print("4. Exit\n")

            user_input = input("Choose an option (1-4): ")

            if user_input == '1':
                amount = int(input("Enter amount to deposit: "))
                account.deposit(amount)
            elif user_input == '2':
                amount = int(input("Enter amount to withdraw: "))
                account.withdraw(amount)
            elif user_input == '3':
                account.check_balance()
            elif user_input == '4':
                print("Thank you for using the Mini Bank Game. Goodbye!")
                break
            else:
                print("Invalid option. Please choose a number between 1 and 4.")
main()
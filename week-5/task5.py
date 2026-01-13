class BankAccount:
    def __init__(self, owner, balance=0):
        self.__owner = owner      # private
        self.__balance = balance  # private

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.__balance:
            print("Insufficient balance.")
            return
        self.__balance -= amount

    def get_balance(self):
        return self.__balance


if __name__ == "__main__":
    owner = input("Enter account owner: ")
    account = BankAccount(owner)

    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check balance")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            amount = float(input("Enter deposit amount: "))
            account.deposit(amount)

        elif choice == "2":
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        elif choice == "3":
            print(f"Current balance: {account.get_balance()}")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")

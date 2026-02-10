class BankAccount:
    # Class attribute
    bank_title = "Python National Bank"

    def __init__(self, customer_name, current_balance, minimum_balance):
        # Instance attributes
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.current_balance += amount
            print(f"${amount} deposited successfully.")
        else:
            print("Deposit amount must be positive.")

    # Withdraw method with validation
    def withdraw(self, amount):
        if self.current_balance - amount < self.minimum_balance:
            print("Withdrawal denied: balance cannot go below the minimum balance.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.current_balance -= amount
            print(f"${amount} withdrawn successfully.")

    # Print customer information
    def print_customer_information(self):
        print("Bank Title:", BankAccount.bank_title)
        print("Customer Name:", self.customer_name)
        print("Current Balance: $", self.current_balance)
        print("Minimum Balance: $", self.minimum_balance)
        print("---------------------------")


# Create at least two different instances
account1 = BankAccount("Alice Johnson", 1000, 200)
account2 = BankAccount("Bob Smith", 500, 100)

# Test account 1
account1.print_customer_information()
account1.deposit(200)
account1.withdraw(900)   # Should be denied
account1.withdraw(500)
account1.print_customer_information()

# Test account 2
account2.print_customer_information()
account2.deposit(100)
account2.withdraw(600)   # Should be denied
account2.withdraw(300)
account2.print_customer_information()

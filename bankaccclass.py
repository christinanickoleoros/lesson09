class BankAcct:
    def __init__(self, name, account_number, amount, interest_rate):
        self.name = name
        self.account_number = account_number
        self.amount = amount
        self.interest_rate = interest_rate  # annual interest rate (e.g., 0.03 for 3%)

    def adjust_interest_rate(self, new_rate):
        """Adjust the account's interest rate."""
        self.interest_rate = new_rate

    def deposit(self, amount):
        """Deposit money into the account."""
        if amount > 0:
            self.amount += amount
            print(f"Deposited ${amount:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        """Withdraw money from the account."""
        if amount > self.amount:
            print("Insufficient funds.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.amount -= amount
            print(f"Withdrew ${amount:.2f}")

    def get_balance(self):
        """Return the current account balance."""
        return self.amount

    def calculate_interest(self, days):
        """Calculate interest based on the number of days."""
        # Simple interest formula: Interest = Principal * Rate * (Days / 365)
        interest = self.amount * self.interest_rate * (days / 365)
        return interest

    def __str__(self):
        """Return account details and balance as a string."""
        return (f"Account Holder: {self.name}\n"
                f"Account Number: {self.account_number}\n"
                f"Balance: ${self.amount:.2f}\n"
                f"Interest Rate: {self.interest_rate * 100:.2f}%")

# ---------------------------
# Test function
# ---------------------------

def test_bank_acct():
    # Create a new account
    acct = BankAcct("Alex Johnson", "123456", 1000.00, 0.03)
    print("Initial Account Info:")
    print(acct)
    print("-" * 40)

    # Test deposit
    acct.deposit(500)
    print(f"Balance after deposit: ${acct.get_balance():.2f}")

    # Test withdraw
    acct.withdraw(200)
    print(f"Balance after withdrawal: ${acct.get_balance():.2f}")

    # Test interest calculation
    days = 30
    interest = acct.calculate_interest(days)
    print(f"Interest earned in {days} days: ${interest:.2f}")

    # Test adjusting interest rate
    acct.adjust_interest_rate(0.05)
    print(f"New interest rate: {acct.interest_rate * 100:.2f}%")

    print("-" * 40)
    print("Final Account Info:")
    print(acct)


# Run the test function when executed directly
if __name__ == "__main__":
    test_bank_acct()

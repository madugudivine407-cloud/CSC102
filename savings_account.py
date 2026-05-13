from Account import Account


class Savings(Account):

    def __init__(self, owner, balance=0):

        super().__init__(owner, balance)

        self.interest_rate = 0.02

        # Withdraw limit attribute
        self.withdraw_limit = 100

    def apply_interest(self):

        interest = self.get_balance() * self.interest_rate

        self.deposit(interest)

        print(f"Interest of {interest} applied. New balance: {self.get_balance()}")

    # Overridden withdraw method
    def withdraw(self, amount):

        if amount > self.withdraw_limit:

            print("Withdrawal exceeds limit of $100")

        else:

            super().withdraw(amount)


# Test the Savings Account

print("------Savings Account------")

savings = Savings("Alice", 1000)

print(f"Initial balance: {savings.get_balance()}")

savings.deposit(500)

savings.withdraw(50)

savings.withdraw(200)

savings.apply_interest()
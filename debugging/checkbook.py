"""
prompt: document the code, fix the code, to prevent the
program from crashing due to invalid input (e.g., non-numeric values), 
and add error handling mechanisms.
"""
class Checkbook:
    """
    A simple checkbook application that allows users to
    deposit money, withdraw money, and check their balance.
    """

    def __init__(self):
        """
        Initialize a new checkbook with a zero balance.
        """
        self.balance = 0.0

    def deposit(self, amount):
        """
        Deposit money into the account.

        Parameters:
            amount (float): Amount to deposit.

        Returns:
            None
        """
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        """
        Withdraw money from the account.

        Parameters:
            amount (float): Amount to withdraw.

        Returns:
            None
        """
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        """
        Display the current account balance.

        Parameters:
            None

        Returns:
            None
        """
        print("Current Balance: ${:.2f}".format(self.balance))


def main():
    """
    Main program loop that processes user commands.
    """
    cb = Checkbook()

    while True:
        action = input(
            "What would you like to do? "
            "(deposit, withdraw, balance, exit): "
        ).strip().lower()

        if action == 'exit':
            print("Thank you for using Checkbook.")
            break

        elif action == 'deposit':
            try:
                amount = float(input("Enter the amount to deposit: $"))

                cb.deposit(amount)

            except ValueError:
                print("Invalid amount. Please enter a numeric value.")

        elif action == 'withdraw':
            try:
                amount = float(input("Enter the amount to withdraw: $"))

                cb.withdraw(amount)

            except ValueError:
                print("Invalid amount. Please enter a numeric value.")

        elif action == 'balance':
            cb.get_balance()

        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
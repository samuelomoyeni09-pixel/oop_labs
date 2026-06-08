# Custom exception for handling insufficient funds
class InsufficientFundsError(Exception):
    pass


class BankAccount:
    # Class attribute for the withdrawal fee
    transaction_fee = 0.50

    def __init__(self, owner: str, matric_no: str, initial_balance: float = 0.0):
        # Validation for negative balance
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.owner = owner
        self.matric_no = matric_no
        # Private attribute prefixing with an underscore
        self._balance = float(initial_balance)

    # Read-only property decorator to expose the balance
    @property
    def balance(self):
        return self._balance

    def deposit(self, amount: float):
        # Validation for positive deposit amounts
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount: float):
        # Validation for positive withdrawal amounts
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        # Calculating total deduction including the class-level transaction fee
        total_deduction = amount + BankAccount.transaction_fee

        # Checking if account has enough funds
        if total_deduction > self._balance:
            raise InsufficientFundsError("Insufficient funds for this withdrawal.")

        self._balance -= total_deduction

    # Class method to instantiate from a dictionary configuration
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            owner=data['owner'],
            matric_no=data['matric_no'],
            initial_balance=data['balance']
        )

    # String representations for printing objects clearly
    def __str__(self):
        return f"Account Owner: {self.owner} ({self.matric_no}) | Current Balance: ${self._balance:.2f}"

    def __repr__(self):
        return f"BankAccount(owner='{self.owner}', matric_no='{self.matric_no}', initial_balance={self._balance})"


# This block automatically runs and displays your details if the file is executed directly
if __name__ == "__main__":
    my_account = BankAccount("Omoyeni Samuel Ayomide", "CPE/2023/1096")
    print("\n--- Project Details ---")
    print(my_account)
    print("-----------------------\n")

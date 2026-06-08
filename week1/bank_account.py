# Custom exception for handling insufficient funds (Requirement 4)
class InsufficientFundsError(Exception):
    pass


class BankAccount:
    # Class attribute for the withdrawal fee (Requirement 5)
    transaction_fee = 0.50

    def __init__(self, owner: str, initial_balance: float = 0.0):
        # Validation for negative balance (Requirement 1)
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.owner = owner
        # Private attribute prefixing with an underscore (Requirement 2)
        self._balance = float(initial_balance)

    # Read-only property decorator to expose the balance (Requirement 2)
    @property
    def balance(self):
        return self._balance

    def deposit(self, amount: float):
        # Validation for positive deposit amounts (Requirement 3)
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount

    def withdraw(self, amount: float):
        # Validation for positive withdrawal amounts (Requirement 4)
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        # Calculating total deduction including the class-level transaction fee
        total_deduction = amount + BankAccount.transaction_fee

        # Checking if account has enough funds (Requirement 4)
        if total_deduction > self._balance:
            raise InsufficientFundsError("Insufficient funds for this withdrawal.")

        self._balance -= total_deduction

    # Class method to instantiate from a dictionary configuration (Requirement 6)
    @classmethod
    def from_dict(cls, data: dict):
        return cls(owner=data['owner'], initial_balance=data['balance'])

    # String representations for printing objects clearly (Requirement 7)
    def __str__(self):
        return f"Account Owner: {self.owner} | Current Balance: ${self._balance:.2f}"

    def __repr__(self):
        return f"BankAccount(owner='{self.owner}', initial_balance={self._balance})"
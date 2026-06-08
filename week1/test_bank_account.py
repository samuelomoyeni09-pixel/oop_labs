import pytest
from bank_account import BankAccount, InsufficientFundsError

def test_account_creation():
    account = BankAccount("Alex", 100.0)
    assert account.owner == "Alex"
    assert account.balance == 100.0

def test_negative_initial_balance():
    with pytest.raises(ValueError):
        BankAccount("Bob", -50.0)

def test_deposit_valid():
    account = BankAccount("Charlie", 50.0)
    account.deposit(25.0)
    assert account.balance == 75.0

def test_deposit_invalid():
    account = BankAccount("Charlie", 50.0)
    with pytest.raises(ValueError):
        account.deposit(-10.0)

def test_withdrawal_and_fee():
    account = BankAccount("David", 100.0)
    # 20.0 withdrawal + 0.50 transaction fee = 20.50 deducted
    account.withdraw(20.0)
    assert account.balance == 79.50

def test_insufficient_funds():
    account = BankAccount("David", 10.0)
    with pytest.raises(InsufficientFundsError):
        account.withdraw(20.0)

def test_from_dict():
    data = {"owner": "Eve", "balance": 250.0}
    account = BankAccount.from_dict(data)
    assert account.owner == "Eve"
    assert account.balance == 250.0
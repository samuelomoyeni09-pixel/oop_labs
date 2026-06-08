import pytest
from bank_account import BankAccount, InsufficientFundsError


def test_account_creation_default_balance():
    my_info = "Omoyeni Samuel Ayomide", "CPE/2023/1096"
    account = BankAccount("Omoyeni Samuel Ayomide", "CPE/2023/1096")

    assert account.owner == "Omoyeni Samuel Ayomide"
    assert account.matric_no == "CPE/2023/1096"
    assert account.balance == 0.0
    print(f"\n-> SUCCESS: Verified default balance of $0.00 for {account.owner} ({account.matric_no})")


def test_negative_initial_balance():
    with pytest.raises(ValueError):
        BankAccount("Omoyeni Samuel Ayomide", "CPE/2023/1096", -50.0)
    print("\n-> SUCCESS: Prevented account creation with a negative balance.")


def test_deposit_valid():
    account = BankAccount("Omoyeni Samuel Ayomide", "CPE/2023/1096")
    account.deposit(50.0)
    assert account.balance == 50.0
    print(f"\n-> SUCCESS: Deposited $50.00. New balance: ${account.balance:.2f}")


def test_deposit_invalid():
    account = BankAccount("Omoyeni Samuel Ayomide", "CPE/2023/1096")
    with pytest.raises(ValueError):
        account.deposit(-10.0)
    print("\n-> SUCCESS: Blocked an invalid negative deposit attempt.")


def test_withdrawal_and_fee():
    account = BankAccount("Omoyeni Samuel Ayomide", "CPE/2023/1096", 100.0)
    account.withdraw(20.0)
    assert account.balance == 79.50
    print(f"\n-> SUCCESS: Withdrew $20.00 + $0.50 fee. Remaining balance: ${account.balance:.2f}")


def test_insufficient_funds():
    account = BankAccount("Omoyeni Samuel Ayomide", "CPE/2023/1096")
    with pytest.raises(InsufficientFundsError):
        account.withdraw(5.0)
    print("\n-> SUCCESS: Caught insufficient funds error during an unauthorized withdrawal.")


def test_from_dict():
    data = {
        "owner": "Omoyeni Samuel Ayomide",
        "matric_no": "CPE/2023/1096",
        "balance": 250.0
    }
    account = BankAccount.from_dict(data)
    assert account.owner == "Omoyeni Samuel Ayomide"
    assert account.matric_no == "CPE/2023/1096"
    assert account.balance == 250.0
    print(f"\n-> SUCCESS: Successfully instantiated account from dictionary configuration for {account.owner}")

"""Session 04: an educational Python banking simulator."""
from datetime import datetime


def login(account):
    for _ in range(3):
        if input("Enter password: ") == account[0]:
            print("Login successful!")
            return True
        print("Wrong password!")
    print("Account locked!")
    return False


def parse_amount(raw):
    if not raw.isascii() or not raw.isdigit():
        raise ValueError("Please enter numbers only.")
    if len(raw) > 100:
        raise ValueError("Please enter at most 100 digits.")
    amount = int(raw)
    if amount <= 0:
        raise ValueError("Amount must be greater than 0.")
    return amount


def transact(account, transactions, kind, raw):
    """Validate first, then update the balance and record the transaction."""
    amount = parse_amount(raw)
    if kind not in ("Deposit", "Withdrawal"):
        raise ValueError("Invalid transaction type.")
    if kind == "Withdrawal" and amount > account[1]:
        raise ValueError("Not enough balance!")
    balance = account[1] + (amount if kind == "Deposit" else -amount)
    transaction = {
        "type": kind,
        "amount": amount,
        "balance": balance,
        "time": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    account[1] = balance
    transactions.append(transaction)
    return transaction


def check_balance(account, transactions):
    print(f"Your balance is: {account[1]} EGP")
    if not transactions:
        print("No transactions yet.")
    for item in reversed(transactions):
        print(f"{item['time']} | {item['type']} | {item['amount']} EGP"
              f" | Balance: {item['balance']} EGP")


def change_password(account, old, new):
    if old != account[0]:
        raise ValueError("Wrong old password!")
    if not new:
        raise ValueError("Password cannot be empty.")
    if new == old:
        raise ValueError("New password cannot be the same as old.")
    account[0] = new


def main():
    account = ["1234", 1000]  # [password, balance]
    transactions = []
    logged_in = login(account)

    while logged_in:
        print("\n--- MENU ---")
        print("1. Check Balance\n2. Deposit\n3. Withdraw\n4. Change Password\n5. Exit")
        choice = input("Choose (1-5): ")
        try:
            if choice == "1":
                check_balance(account, transactions)
            elif choice in ("2", "3"):
                kind = "Deposit" if choice == "2" else "Withdrawal"
                item = transact(account, transactions, kind, input("Enter amount: "))
                print(f"{kind} successful! New balance: {item['balance']} EGP")
                print(f"Transaction time: {item['time']}")
            elif choice == "4":
                old = input("Enter old password: ")
                if old != account[0]:
                    raise ValueError("Wrong old password!")
                change_password(account, old, input("Enter new password: "))
                logged_in = False
                print("Password changed! Please log in with your new password.")
                logged_in = login(account)
            elif choice == "5":
                logged_in = False
                print("Goodbye!")
            else:
                print("Invalid choice! Pick 1 to 5.")
        except ValueError as error:
            print(error)

    return account, transactions


if __name__ == "__main__":
    main()

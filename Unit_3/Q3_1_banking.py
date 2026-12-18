# Name: Animesh Bhawnani
# Roll Number: RU-25-10194
# Unit: 3 | Question: 3.1 - Multi-Account Banking Application

from decimal import Decimal, InvalidOperation

class BankAccount:
    total_accounts = 0
    interest_rate = 4

    def __init__(self, number):
        if not self.valid(number):
            raise ValueError("Use a six-digit number.")
        self._number = number
        self.__balance = 0
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def valid(number):
        return len(number) == 6 and number.isdecimal()

    @classmethod
    def set_rate(cls, rate):
        if not 0 <= rate <= 100:
            raise ValueError("Rate must be between 0 and 100.")
        cls.interest_rate = rate

    def deposit(self, amount, note="Deposit"):
        if amount <= 0: raise ValueError("Enter a positive amount.")
        self.__balance += amount
        self.history.append(f"{note} +{amount:.2f}")

    def withdraw(self, amount, note="Withdrawal"):
        if amount <= 0: raise ValueError("Enter a positive amount.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount
        self.history.append(f"{note} -{amount:.2f}")

    def transfer(self, other, amount):
        if self == other:
            raise ValueError("Choose a different account.")
        self.withdraw(amount, "To " + other._number)
        other.deposit(amount, "From " + self._number)

    def show(self):
        print("\n".join(self.history))
        print(f"Balance: Rs. {self.__balance:.2f}")

def amount():
    # Decimal keeps the paise exact.
    money = Decimal(input("Amount: "))
    if not money.is_finite() or money != round(money, 2):
        raise ValueError("Use a positive amount with up to two decimal places.")
    return money

accounts = {}
while True:
    print(f"Accounts: {BankAccount.total_accounts} | Interest: {BankAccount.interest_rate}%")
    print("1 Open  2 Deposit  3 Withdraw  4 Transfer  5 Statement  6 Set interest  0 Exit")
    choice = input("Choice: ")
    if choice == "0":
        break
    try:
        if choice == "6":
            BankAccount.set_rate(float(input("Rate (%): ")))
            continue
        if choice not in ("1", "2", "3", "4", "5"):
            print("Invalid choice.")
            continue

        number = input("Account number (6 digits): ")
        if choice == "1":
            if number in accounts:
                raise ValueError("Account already exists.")
            accounts[number] = BankAccount(number)
            print("Account opened.")
            continue

        account = accounts[number]
        if choice == "2":
            account.deposit(amount())
        elif choice == "3":
            account.withdraw(amount())
        elif choice == "4":
            other = accounts[input("Recipient account number: ")]
            account.transfer(other, amount())
        account.show()
    except KeyError:
        print("Account not found.")
    except InvalidOperation:
        print("Enter a valid amount.")
    except ValueError as error:
        print(error)

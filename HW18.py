class BankAccount:

    bank_name = "TPH Bank"
    __total_accounts = 0

    def __init__(self, owner, balance):
        if not self.valid_amount(balance):
            raise ValueError("Balance must be positive number")

        self._owner = owner
        self.__balance = balance

        BankAccount.__total_accounts += 1
        self.__account_number = f"AN{BankAccount.__total_accounts}"

    def deposit(self, amount):
        if not self.valid_amount(amount):
            raise ValueError("You must deposit valid amount of money")

        self.__balance += amount

    def withdraw(self, amount):
        if not self.valid_amount(amount):
            raise ValueError("You must withdraw valid amount")

        if amount > self.__balance:
            raise ValueError("You dont have enough money")

        self.__balance -= amount

    def check_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    def change_owner(self, new_owner):
        self._owner = new_owner

    @classmethod
    def get_total_accounts(cls):
        return cls.__total_accounts

    @staticmethod
    def valid_amount(amount):
        return type(amount) in (int, float) and 0 < amount < float("inf")

    def __str__(self):
        return f"Account: {self.__account_number} | Owner: {self._owner}"


account1 = BankAccount("Tengiz Pareshishvili", 1500)
account2 = BankAccount("Mariam Simsive", 2000)

print(account1)
print(account2)

account1.deposit(500)
account1.withdraw(300)

print("Account number:", account1.get_account_number())
print("Balance:", account1.check_balance())

account1.change_owner("Tengiz Pareshishvili")

print(account1)
print("Total accounts :", BankAccount.get_total_accounts())
from abc import ABC, abstractmethod
class BankAccount(ABC):
    def __init__(self, account_holder, initial_balance):
        self._account_holder = account_holder      
        self.__balance = initial_balance     
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. Updated Balance: ₹{self.__balance}")
        else:
            print("Error: Deposit amount must be positive.")

    def _deduct_balance(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    @abstractmethod
    def withdraw(self, amount):
        pass

class SavingsAccount(BankAccount):
    def __init__(self, account_holder, initial_balance, min_balance=500):
        super().__init__(account_holder, initial_balance)
        self.min_balance = min_balance

    def withdraw(self, amount):
        if self.get_balance() - amount >= self.min_balance:
            self._deduct_balance(amount)
            print(f"Withdrew ₹{amount}. Remaining Balance: ₹{self.get_balance()}")
        else:
            print(f"Withdrawal denied! Minimum balance of ₹{self.min_balance} must be maintained.")

account = SavingsAccount("Aarav Sharma", 5000)

print(f"Account Holder : {account._account_holder}")
print(f"Initial Balance: ₹{account.get_balance()}\n")

account.deposit(1500)
account.withdraw(4000)
account.withdraw(2500)  
try:
    print(account.__balance)
except AttributeError:
    print("\nSecurity Check: Direct access to private '__balance' is blocked!")

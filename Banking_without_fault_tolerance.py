"""
What's Missing: Fault Tolerance
 - No Error Handling for System Crashes:
  -- If the system crashes during a transaction (e.g., during a transfer between two accounts), there's no mechanism to roll back or ensure consistency.
  -- Example Failure: If the system crashes after withdrawing from one account but before depositing into the second account, funds may be lost.
 - No Logging or Monitoring:
  -- There is no logging mechanism in place to track the system's operations. If an error occurs, administrators will have no way of knowing what went wrong.
 - No Redundancy or Failover:
  -- If the system fails (e.g., hardware or software failure), there is no secondary system or database replication in place to take over or restore the data.
 - No Data Integrity Checks:
  -- There's no validation of data integrity. For example, if data corruption occurs during a transaction, there's no way to detect or correct it.
 - No Recovery Mechanisms:
  -- After a system failure, there's no mechanism to restore the system to its previous state or to recover lost transactions.
"""


class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Deposit money into the account."""
        if amount > 0:
            self.balance += amount
            print(
                f"Deposited {amount} to account {self.account_number}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        """Withdraw money from the account."""
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(
                f"Withdrew {amount} from account {self.account_number}. New balance: {self.balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        """Check the balance of the account."""
        return self.balance


class BankingSystem:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, owner, initial_balance=0):
        """Create a new bank account."""
        if account_number not in self.accounts:
            self.accounts[account_number] = BankAccount(
                account_number, owner, initial_balance)
            print(
                f"Account created for {owner}. Account Number: {account_number}, Initial Balance: {initial_balance}")
        else:
            print(f"Account {account_number} already exists.")

    def find_account(self, account_number):
        """Find an account by account number."""
        return self.accounts.get(account_number, None)

    def deposit_to_account(self, account_number, amount):
        """Deposit money into a specific account."""
        account = self.find_account(account_number)
        if account:
            account.deposit(amount)
        else:
            print(f"Account {account_number} not found.")

    def withdraw_from_account(self, account_number, amount):
        """Withdraw money from a specific account."""
        account = self.find_account(account_number)
        if account:
            account.withdraw(amount)
        else:
            print(f"Account {account_number} not found.")

    def transfer_funds(self, from_account_number, to_account_number, amount):
        """Transfer funds between two accounts."""
        from_account = self.find_account(from_account_number)
        to_account = self.find_account(to_account_number)

        if from_account and to_account:
            if from_account.balance >= amount:
                from_account.withdraw(amount)
                to_account.deposit(amount)
                print(
                    f"Transferred {amount} from account {from_account_number} to account {to_account_number}.")
            else:
                print("Insufficient funds for the transfer.")
        else:
            print("One or both accounts not found.")


# Example Usage
banking_system = BankingSystem()

# Creating accounts
banking_system.create_account(101, "Alice", 500)
banking_system.create_account(102, "Bob", 300)

# Depositing money
banking_system.deposit_to_account(101, 200)
banking_system.deposit_to_account(102, 150)

# Withdrawing money
banking_system.withdraw_from_account(101, 100)
banking_system.withdraw_from_account(102, 50)

# Transfer between accounts
banking_system.transfer_funds(101, 102, 200)

# Checking final balances
alice_account = banking_system.find_account(101)
bob_account = banking_system.find_account(102)

if alice_account:
    print(f"Alice's final balance: {alice_account.get_balance()}")
if bob_account:
    print(f"Bob's final balance: {bob_account.get_balance()}")

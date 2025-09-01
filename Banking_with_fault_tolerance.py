"""
Key Fault Tolerance Features Added:
 - Logging:
  -- Logs every action (such as deposits, withdrawals, transfers) and system events (such as crashes and recoveries).
  -- Logs are useful for monitoring, troubleshooting, and postmortem analysis of failures.
 - Exception Handling:
  -- Added try-except blocks around critical operations like deposits, withdrawals, and transfers to catch and handle errors gracefully without crashing the entire system.
  -- Prevents system-wide failures due to exceptions in individual transactions.
 - Transaction Logging:
  -- Each successful transaction is logged in a list for auditing and potential recovery in case of system failure.
  -- Allows tracking of actions to aid in restoration if necessary.
 - Data Backup and Restoration:
  -- After every critical transaction (account creation, deposit, withdrawal, transfer), the system state is backed up.
  -- If the system crashes (as simulated by simulate_system_crash()), the state can be restored from the most recent backup, preventing loss of data.
 - Simulated System Crash and Recovery:
  -- The method simulate_system_crash() mimics a system crash by pausing the system and then restoring the state from the last backup, demonstrating how fault tolerance allows recovery from unexpected failures.
"""

import logging
import random
import time
import copy

# Configure logging to save to a file instead of console
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler("banking_system.log", mode='w'),  # Log to file for persistence
                              logging.StreamHandler()])  # Optional: Keep logging to console too


class BankAccount:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Deposit money into the account."""
        if amount > 0:
            self.balance += amount
            logging.info(
                f"Deposited {amount} to account {self.account_number}. New balance: {self.balance}")
        else:
            logging.error("Deposit amount must be positive.")
            raise ValueError("Deposit amount must be positive.")

    def withdraw(self, amount):
        """Withdraw money from the account."""
        if 0 < amount <= self.balance:
            self.balance -= amount
            logging.info(
                f"Withdrew {amount} from account {self.account_number}. New balance: {self.balance}")
        else:
            logging.error("Insufficient funds or invalid withdrawal amount.")
            raise ValueError(
                "Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        """Check the balance of the account."""
        return self.balance


class BankingSystem:
    def __init__(self):
        self.accounts = {}  # Main account storage
        self.transaction_log = []  # Log of all transactions for recovery
        self.backup_accounts = {}  # Backup storage to recover in case of failure

    def create_account(self, account_number, owner, initial_balance=0):
        """Create a new bank account."""
        if account_number not in self.accounts:
            self.accounts[account_number] = BankAccount(
                account_number, owner, initial_balance)
            logging.info(
                f"Account created for {owner}. Account Number: {account_number}, Initial Balance: {initial_balance}")
            self.backup_data()  # Fault tolerance: Backup the system after account creation
        else:
            logging.error(f"Account {account_number} already exists.")
            raise ValueError(f"Account {account_number} already exists.")

    def find_account(self, account_number):
        """Find an account by account number."""
        return self.accounts.get(account_number, None)

    def deposit_to_account(self, account_number, amount):
        """Deposit money into a specific account."""
        account = self.find_account(account_number)
        if account:
            try:
                account.deposit(amount)
                self.log_transaction(
                    f"Deposit {amount} to account {account_number}")
                self.backup_data()  # Fault tolerance: Backup after successful deposit
            except Exception as e:
                logging.error(
                    f"Failed to deposit to account {account_number}: {e}")
        else:
            logging.error(f"Account {account_number} not found.")
            raise ValueError(f"Account {account_number} not found.")

    def withdraw_from_account(self, account_number, amount):
        """Withdraw money from a specific account."""
        account = self.find_account(account_number)
        if account:
            try:
                account.withdraw(amount)
                self.log_transaction(
                    f"Withdraw {amount} from account {account_number}")
                self.backup_data()  # Fault tolerance: Backup after withdrawal
            except Exception as e:
                logging.error(
                    f"Failed to withdraw from account {account_number}: {e}")
        else:
            logging.error(f"Account {account_number} not found.")
            raise ValueError(f"Account {account_number} not found.")

    def transfer_funds(self, from_account_number, to_account_number, amount):
        """Transfer funds between two accounts."""
        from_account = self.find_account(from_account_number)
        to_account = self.find_account(to_account_number)

        if from_account and to_account:
            try:
                # Check for sufficient funds before proceeding
                if from_account.balance >= amount:
                    from_account.withdraw(amount)
                    to_account.deposit(amount)
                    self.log_transaction(
                        f"Transfer {amount} from account {from_account_number} to account {to_account_number}")
                    self.backup_data()  # Fault tolerance: Backup after transfer
                else:
                    logging.error(
                        f"Insufficient funds in account {from_account_number} for transfer.")
                    raise ValueError("Insufficient funds for transfer.")
            except Exception as e:
                logging.error(f"Transfer failed: {e}")
        else:
            logging.error("One or both accounts not found.")
            raise ValueError("One or both accounts not found.")

    def log_transaction(self, message):
        """Log the transaction for recovery purposes."""
        self.transaction_log.append(message)
        logging.info(f"Transaction logged: {message}")

    def backup_data(self):
        """Backup the current state of the accounts to allow recovery."""
        # Fault tolerance: Use deep copy to create a backup of the entire system state
        self.backup_accounts = copy.deepcopy(self.accounts)
        logging.info("Backup created for all accounts.")

    def restore_data(self):
        """Restore the system state from the last backup."""
        # Fault tolerance: Restore data from the most recent backup in case of failure
        if self.backup_accounts:
            self.accounts = copy.deepcopy(self.backup_accounts)
            logging.info("System state restored from backup.")
        else:
            # If no backup exists, issue a warning
            logging.warning("No backup found to restore.")

    def simulate_system_crash(self):
        """Simulate a system crash for fault tolerance testing."""
        logging.warning("System crash simulated!")  # Log the simulated crash
        time.sleep(2)  # Simulate downtime
        self.restore_data()  # Fault tolerance: Automatically recover from backup after the crash


# Example Usage with Fault Tolerance

banking_system = BankingSystem()

# Creating accounts with backup and logging
try:
    banking_system.create_account(101, "Alice", 500)
    banking_system.create_account(102, "Bob", 300)
except Exception as e:
    logging.error(e)

# Depositing money with fault tolerance
try:
    banking_system.deposit_to_account(101, 200)
    banking_system.deposit_to_account(102, 150)
except Exception as e:
    logging.error(e)

# Simulate a system crash
banking_system.simulate_system_crash()

# Withdrawing money with fault tolerance
try:
    banking_system.withdraw_from_account(101, 100)
    banking_system.withdraw_from_account(102, 50)
except Exception as e:
    logging.error(e)

# Transfer between accounts with fault tolerance
try:
    banking_system.transfer_funds(101, 102, 200)
except Exception as e:
    logging.error(e)

# Checking final balances
alice_account = banking_system.find_account(101)
bob_account = banking_system.find_account(102)

if alice_account:
    logging.info(f"Alice's final balance: {alice_account.get_balance()}")
if bob_account:
    logging.info(f"Bob's final balance: {bob_account.get_balance()}")

# Simple Banking System using Functions, Recursion & File Handling

FILE_NAME = "bank.txt"

# Function to save account details to file
def save_account(name, balance):
    with open(FILE_NAME, "w") as file:
        file.write(name + "\n")
        file.write(str(balance))

# Function to read account details from file
def read_account():
    with open(FILE_NAME, "r") as file:
        name = file.readline().strip()
        balance = int(file.readline().strip())
    return name, balance

# Deposit function
def deposit(balance):
    amount = int(input("Enter deposit amount: "))
    balance += amount
    print("Amount deposited successfully.")
    save_account(account_holder, balance)
    return balance

# Withdraw function
def withdraw(balance):
    amount = int(input("Enter withdrawal amount: "))
    if amount <= balance:
        balance -= amount
        print("Withdrawal successful.")
        save_account(account_holder, balance)
    else:
        print("Insufficient balance.")
    return balance

# Recursive menu function
def banking_menu(balance):
    print("\nChoose operation:")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        balance = deposit(balance)
        banking_menu(balance)   # recursion
    elif choice == "2":
        balance = withdraw(balance)
        banking_menu(balance)   # recursion
    elif choice == "3":
        name, final_balance = read_account()
        print("\n--- ACCOUNT SUMMARY ---")
        print("Account Holder:", name)
        print("Final Balance: ₹", final_balance)
    else:
        print("Invalid choice.")
        banking_menu(balance)   # recursion

# ---- Program Starts Here ----
account_holder = input("Enter account holder name: ")
balance = int(input("Enter initial balance: "))

save_account(account_holder, balance)
banking_menu(balance)

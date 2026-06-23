balance = 5990

account_owner = input("Enter your ID or Name: ")

if account_owner.strip().lower() == "sabaeman":
    print("Welcome 🎉 to your bank account")

    def deposit(amount):
        global balance
        balance = balance + amount
        print(f"Now your balance is: {balance}")
        return balance

    def withdraw(amount):
        global balance

        if amount > balance:
            print("Insufficient balance!")
        else:
            balance = balance - amount
            print(f"After withdrawal, your balance is: {balance}")

        return balance

    def check_balance():
        print(f"Total balance in your account is: {balance}")

    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            amount = int(input("Enter amount: "))
            deposit(amount)

        elif choice == "2":
            amount = int(input("Enter amount: "))
            withdraw(amount)

        elif choice == "3":
            check_balance()

        elif choice == "4":
            print("Thank you for using our bank.")
            break

        else:
            print("Invalid choice!")

else:
    print("Invalid ID")
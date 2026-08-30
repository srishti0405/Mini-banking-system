# ------------------------------------------
# Mini Banking System
# Author: Srishti Kushwaha
# ------------------------------------------

balance = 2000


def deposit():
    global balance

    amount = int(input("Enter amount to deposit: ₹"))

    while amount > 50000 or amount <= 0:
        print("You can deposit only between ₹1 and ₹50,000.")
        amount = int(input("Enter amount again: ₹"))

    balance += amount
    print(f"✅ ₹{amount} deposited successfully.")
    print(f"Current Balance: ₹{balance}")


def withdraw():
    global balance

    amount = int(input("Enter amount to withdraw: ₹"))

    while amount > balance or amount <= 0:
        print("❌ Invalid amount or insufficient balance.")
        amount = int(input("Enter amount again: ₹"))

    balance -= amount
    print(f"✅ ₹{amount} withdrawn successfully.")
    print(f"Current Balance: ₹{balance}")


def check_balance():
    print(f"💰 Your Current Balance is: ₹{balance}")


def menu():
    print("\n" + "=" * 35)
    print("      MINI BANKING SYSTEM")
    print("=" * 35)
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")


while True:
    menu()

    try:
        choice = int(input("Enter your choice (1-4): "))

        if choice == 1:
            deposit()

        elif choice == 2:
            withdraw()

        elif choice == 3:
            check_balance()

        elif choice == 4:
            print("🙏 Thank you for using Mini Banking System!")
            break

        else:
            print("❌ Invalid choice. Please select 1 to 4.")

    except ValueError:
        print("⚠ Please enter numbers only.")

    option = input("\nDo you want to continue? (Y/N): ").lower()

    if option == "n":
        print("👋 Goodbye!")
        break
    
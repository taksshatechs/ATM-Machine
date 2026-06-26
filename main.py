PIN = "1234"
balance = 5000.00

def check_pin():
    for attempt in range(3):
        entered = input("Enter PIN: ").strip()
        if entered == PIN:
            return True
        remaining = 2 - attempt
        if remaining > 0:
            print(f"Wrong PIN. {remaining} attempt(s) left.")
    print("Card blocked. Too many wrong attempts.")
    return False

def deposit():
    global balance
    try:
        amount = float(input("Enter deposit amount: ₹"))
        if amount <= 0:
            print("Amount must be positive.")
            return
        balance += amount
        print(f"✅ ₹{amount:.2f} deposited. New balance: ₹{balance:.2f}")
    except ValueError:
        print("Invalid amount.")

def withdraw():
    global balance
    try:
        amount = float(input("Enter withdrawal amount: ₹"))
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > balance:
            print("❌ Insufficient funds.")
        else:
            balance -= amount
            print(f"✅ ₹{amount:.2f} withdrawn. New balance: ₹{balance:.2f}")
    except ValueError:
        print("Invalid amount.")

def main():
    print("=" * 35)
    print("       🏧 ATM Machine")
    print("=" * 35)

    if not check_pin():
        return

    print("\nWelcome! Access granted.")

    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("\nChoose (1-4): ").strip()

        if choice == '1':
            print(f"\n  💰 Current Balance: ₹{balance:.2f}")
        elif choice == '2':
            deposit()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

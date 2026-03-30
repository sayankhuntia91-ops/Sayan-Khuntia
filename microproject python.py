import datetime

class ATM:
    def __init__(self, name, pin, balance=10000):
        self.name = name
        self.__pin = pin
        self.balance = balance
        self.transaction_history = []
        self.daily_withdrawal_limit = 20000
        self.withdrawn_today = 0

    # ---------------- AUTHENTICATION ----------------
    def authenticate(self):
        attempts = 3
        while attempts > 0:
            entered_pin = input("Enter your PIN: ")
            if entered_pin == self.__pin:
                print("\n✅ Login Successful!\n")
                return True
            else:
                attempts -= 1
                print(f"❌ Incorrect PIN. Attempts left: {attempts}")
        print("🚫 Card Blocked. Too many incorrect attempts.")
        return False

    # ---------------- MENU ----------------
    def show_menu(self):
        while True:
            print("\n====== ATM MENU ======")
            print("1. Balance Inquiry")
            print("2. Cash Deposit")
            print("3. Cash Withdrawal")
            print("4. Mini Statement")
            print("5. Exit")

            choice = input("Select an option: ")

            if choice == '1':
                self.check_balance()
            elif choice == '2':
                self.deposit()
            elif choice == '3':
                self.withdraw()
            elif choice == '4':
                self.mini_statement()
            elif choice == '5':
                print("💳 Thank you for using ATM. Goodbye!")
                break
            else:
                print("⚠️ Invalid choice. Try again.")

    # ---------------- BALANCE ----------------
    def check_balance(self):
        print(f"💰 Current Balance: ₹{self.balance}")

    # ---------------- DEPOSIT ----------------
    def deposit(self):
        try:
            amount = float(input("Enter amount to deposit: ₹"))
            if amount <= 0:
                print("⚠️ Invalid amount.")
                return

            self.balance += amount
            self.record_transaction("Deposit", amount)
            print(f"✅ ₹{amount} deposited successfully.")

        except ValueError:
            print("⚠️ Invalid input.")

    # ---------------- WITHDRAW ----------------
    def withdraw(self):
        try:
            amount = float(input("Enter amount to withdraw: ₹"))

            if amount <= 0:
                print("⚠️ Invalid amount.")
                return

            if amount > self.balance:
                print("❌ Insufficient balance.")
                return

            if self.balance - amount < 1000:
                print("❌ Minimum balance of ₹1000 must be maintained.")
                return

            if self.withdrawn_today + amount > self.daily_withdrawal_limit:
                print("❌ Daily withdrawal limit exceeded.")
                return

            self.balance -= amount
            self.withdrawn_today += amount
            self.record_transaction("Withdraw", amount)

            print(f"✅ ₹{amount} withdrawn successfully.")

        except ValueError:
            print("⚠️ Invalid input.")

    # ---------------- MINI STATEMENT ----------------
    def mini_statement(self):
        print("\n------ MINI STATEMENT ------")
        if not self.transaction_history:
            print("No transactions yet.")
            return

        for txn in self.transaction_history[-5:]:
            print(txn)

    # ---------------- TRANSACTION LOGGER ----------------
    def record_transaction(self, txn_type, amount):
        time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        entry = f"{time} | {txn_type} | ₹{amount}"
        self.transaction_history.append(entry)


# ---------------- MAIN PROGRAM ----------------
def main():
    print("🏦 Welcome to Python ATM System")

    # Dummy account (can extend to multiple users)
    user = ATM(name="Rushil", pin="1234", balance=15000)

    if user.authenticate():
        user.show_menu()


if __name__ == "__main__":
    main()
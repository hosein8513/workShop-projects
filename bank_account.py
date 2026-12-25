class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.is_active = True      
        self._history = []        
        self.balance = balance     

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    def __eq__(self, other):
        return self.balance == other.balance

    def __lt__(self, other):
        return self.balance < other.balance

    def __add__(self, other):
        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance
        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        if not self.is_active:
            return False
        if self.balance == 0:
            return False
        return True


def main():
    print("--- 1. ساخت حساب و نمایش اطلاعات ---")
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    print("\n--- 2. عملیات و تاریخچه تراکنش‌ها ---")
    try:
        account.deposit(2000)
        account.withdraw(1000)
        account += 1000
    except ValueError as e:
        print("خطا:", e)

    try:
        account.withdraw(100000)
    except ValueError as e:
        print("خطا:", e)

    print("تاریخچه:", account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("اولین تراکنش:", account[0])
    print("دومین تراکنش:", account[1])
    print(account)

    print("\n--- 3. اعتبارسنجی موجودی ---")
    try:
        account.balance = -500
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 4. ساخت حساب دوم ---")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("\n--- 5. عملگرهای مقایسه ---")
    print(account == acc2)
    print(account > acc2)
    print(account < acc2)

    print("\n--- 6. عملگر جمع ---")
    acc3 = account + acc2
    print(acc3)

    print("\n--- 7. غیرفعال کردن حساب ---")
    account.close_account()
    try:
        account.deposit(500)
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 8. تبدیل نوع و وضعیت منطقی ---")
    print(float(account))

    if account:
        print("حساب فعال است و موجودی دارد")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")


if __name__ == "__main__":
    main()

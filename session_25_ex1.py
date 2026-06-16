class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__balance = 0  # private
        self.account_name = account_name  # dùng setter

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, value):
        cleaned = value.strip()
        if not cleaned:
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = cleaned.upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return

        total = amount + BankAccount.transaction_fee

        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return

        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

def open_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")

    while True:
        acc_number = input("Nhập số tài khoản 10 chữ số: ")
        if BankAccount.validate_account_number(acc_number):
            name = input("Nhập tên chủ tài khoản: ")
            account = BankAccount(acc_number, name)
            print("Mở tài khoản thành công!")
            print(f"Số tài khoản: {acc_number}")
            print(f"Tên chủ tài khoản: {account.account_name}")
            return account
        else:
            print("Số tài khoản không hợp lệ!")
            print("Số tài khoản phải gồm đúng 10 chữ số.")


def show_account_info(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    account.display_info()


def transaction(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")

    sub_choice = input("Chọn loại giao dịch (1-2): ")

    try:
        amount = int(input("Nhập số tiền giao dịch: "))
    except:
        print("Số tiền không hợp lệ")
        return

    match sub_choice:
        case "1":
            account.deposit(amount)
            print(f"Số dư mới: {account.balance:,} VND")

        case "2":
            account.withdraw(amount)
            print(f"Số dư mới: {account.balance:,} VND")

        case _:
            print("Lựa chọn không hợp lệ!")


def update_account_name(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return

    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")

    old_name = account.account_name
    account.account_name = new_name

    if account.account_name != old_name:
        print(f"Cập nhật thành công. Tên mới: {account.account_name}")


def update_fee():
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí hiện tại: {BankAccount.transaction_fee:,} VND")

    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
        BankAccount.update_transaction_fee(new_fee)
    except:
        print("Phí giao dịch không hợp lệ")


def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")

        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case "1":
                current_account = open_account()

            case "2":
                show_account_info(current_account)

            case "3":
                transaction(current_account)

            case "4":
                update_account_name(current_account)

            case "5":
                update_fee()

            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")

main()
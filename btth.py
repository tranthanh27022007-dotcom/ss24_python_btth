from tabulate import tabulate
import re

class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_status(self):
        self.is_available = not self.is_available

menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def input_menu_choice():
    while True:
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice in ["1", "2", "3", "4"]:
            return choice

        print("Lỗi: Vui lòng nhập từ 1 đến 4!")

def input_drink_code():
    while True:
        code = input("Nhập mã đồ uống: ").strip().upper()

        if not code:
            print("Lỗi: Mã đồ uống không được để trống!")
            continue

        if not re.fullmatch(r"[A-Z]{2}\d{2}", code):
            print("Lỗi: Mã phải theo định dạng VD: CF01, TS01...")
            continue

        duplicated = False

        for drink in menu:
            if drink.code == code:
                duplicated = True
                break

        if duplicated:
            print("Lỗi: Mã đồ uống đã tồn tại!")
            continue

        return code

def input_drink_name():
    while True:
        name = input("Nhập tên đồ uống: ").strip()

        if not name:
            print("Lỗi: Tên đồ uống không được để trống!")
            continue

        if len(name) < 3:
            print("Lỗi: Tên phải có ít nhất 3 ký tự!")
            continue

        if len(name) > 50:
            print("Lỗi: Tên không được vượt quá 50 ký tự!")
            continue

        return name

def input_drink_price():
    while True:
        try:
            price = int(input("Nhập giá đồ uống: "))

            if price <= 0:
                print("Lỗi: Giá phải lớn hơn 0!")
                continue

            if price > 1_000_000:
                print("Lỗi: Giá không hợp lệ!")
                continue

            return price

        except ValueError:
            print("Lỗi: Giá phải là số nguyên!")

def find_drink_by_code():
    while True:
        code = input(
            "Nhập mã đồ uống cần cập nhật: "
        ).strip().upper()

        if not code:
            print("Lỗi: Không được để trống!")
            continue

        for drink in menu:
            if drink.code == code:
                return drink

        print("Không tìm thấy đồ uống!")

def display_drinks():
    if not menu:
        print("\nHiện chưa có đồ uống nào!")
        return

    table = []

    for drink in menu:
        status = (
            "Đang bán"
            if drink.is_available
            else "Ngừng bán"
        )

        table.append([
            drink.code,
            drink.name,
            f"{drink.price:,} VNĐ",
            status
        ])

    print("\n=== DANH SÁCH ĐỒ UỐNG ===")

    print(
        tabulate(
            table,
            headers=[
                "Mã",
                "Tên đồ uống",
                "Giá",
                "Trạng thái"
            ],
            tablefmt="grid"
        )
    )

def add_drink():
    print("\n=== THÊM ĐỒ UỐNG ===")

    code = input_drink_code()
    name = input_drink_name()
    price = input_drink_price()

    new_drink = Drink(code, name, price)

    menu.append(new_drink)

    print("Thêm đồ uống thành công!")

def update_status():
    print("\n=== CẬP NHẬT TRẠNG THÁI ===")

    drink = find_drink_by_code()

    drink.toggle_status()

    status = (
        "Đang bán"
        if drink.is_available
        else "Ngừng bán"
    )

    print(
        f"Cập nhật thành công! "
        f"Trạng thái mới: {status}"
    )

def show_menu():
    print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")

def main():
    while True:
        show_menu()

        choice = input_menu_choice()

        if choice == "1":
            display_drinks()

        elif choice == "2":
            add_drink()

        elif choice == "3":
            update_status()

        elif choice == "4":
            print("\nCảm ơn bạn đã sử dụng chương trình!")
            break

if __name__ == "__main__":
    main()


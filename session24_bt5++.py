class BistroTable:
    _vat_rate = 0.08

    def __init__(self, table_id, capacity):
        self.__table_id = table_id.upper()
        self.capacity = capacity
        self.__current_bill = 0

    @property
    def table_id(self):
        return self.__table_id

    @property
    def current_bill(self):
        return self.__current_bill

    @property
    def status(self):
        if self.__current_bill == 0:
            return "Đang trống"
        return "Có khách"

    @property
    def final_bill(self):
        return int(self.__current_bill * (1 + BistroTable._vat_rate))

    def order_dish(self, amount):
        if amount <= 0:
            print("Vui lòng nhập số tiền là một số nguyên dương!")
            return
        self.__current_bill += amount

    def cancel_dish(self, amount):
        if amount <= 0:
            print("Vui lòng nhập số tiền là một số nguyên dương!")
            return False

        if amount > self.__current_bill:
            print("Lỗi: Số tiền giảm trừ vượt quá giá trị hóa đơn hiện tại!")
            return False

        self.__current_bill -= amount
        return True

    def checkout(self):
        if self.__current_bill == 0:
            print("Lỗi: Bàn này hiện đang trống, không có hóa đơn để thanh toán!")
            return

        print(f"\n--- HÓA ĐƠN THANH TOÁN BÀN {self.table_id} ---")
        print(f"Số tiền món ăn: {self.current_bill:,}đ")
        print(f"Thuế suất VAT áp dụng: {BistroTable._vat_rate * 100:.0f}%")
        print(f"Tổng tiền cần thanh toán (gồm thuế): {self.final_bill:,}đ")
        print("-----------------------------------")

        self.__current_bill = 0

        print(f">> Thanh toán thành công! Bàn '{self.table_id}' đã được dọn sạch và chuyển sang trạng thái Đang trống.")

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 0.2:
            cls._vat_rate = new_rate
            print(f">> Thông báo: Rikkei Bistro cập nhật thuế suất VAT mới ở mức {new_rate * 100:.0f}% thành công!")
        else:
            print("Tỷ lệ thuế không hợp lệ!")

    @staticmethod
    def is_valid_table_id(table_id):
        table_id = table_id.upper()
        return table_id.startswith("TB") and len(table_id) >= 3


table_records = [
    BistroTable("TB01", 4),
    BistroTable("TB02", 2),
    BistroTable("TB03", 8)
]


def find_table(table_id):
    table_id = table_id.upper()

    for table in table_records:
        if table.table_id == table_id:
            return table

    return None


def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN - RIKKEI BISTRO =====")
        print("1. Hiển thị sơ đồ & Trạng thái bàn ăn")
        print("2. Gọi món mới (Tăng tiền hóa đơn)")
        print("3. Hủy món / Giảm trừ hóa đơn")
        print("4. Cập nhật thuế suất VAT toàn nhà hàng")
        print("5. Thanh toán hóa đơn & Trả bàn trống")
        print("6. Thoát chương trình")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            print("\n--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---")

            for i, table in enumerate(table_records, start=1):
                print(
                    f"{i}. Mã bàn: {table.table_id} | "
                    f"Sức chứa: {table.capacity} người | "
                    f"Tạm tính: {table.current_bill:,}đ | "
                    f"Trạng thái: {table.status}"
                )

        elif choice == "2":
            print("\n--- GỌI MÓN MỚI ---")

            table_id = input("Nhập mã bàn gọi món: ").upper()

            if not BistroTable.is_valid_table_id(table_id):
                print("Mã bàn không hợp lệ!")
                continue

            table = find_table(table_id)

            if table:
                try:
                    amount = int(input("Nhập giá tiền món ăn mới: "))
                    table.order_dish(amount)

                    print(f">> Thành công: Đã ghi nhận món ăn {amount:,}đ vào Bàn '{table.table_id}'.")
                    print(f">> Số tiền tạm tính hiện tại của bàn: {table.current_bill:,}đ.")

                except:
                    print("Vui lòng nhập số tiền là một số nguyên dương!")

        elif choice == "3":
            print("\n--- HỦY MÓN / GIẢM TRỪ HÓA ĐƠN ---")

            table_id = input("Nhập mã bàn cần hủy món: ").upper()

            table = find_table(table_id)

            if table:
                try:
                    amount = int(input("Nhập giá trị món muốn giảm trừ: "))

                    if table.cancel_dish(amount):
                        print(f">> Thành công: Đã giảm trừ {amount:,}đ khỏi Bàn '{table.table_id}' do sự cố bếp.")
                        print(f">> Số tiền tạm tính còn lại: {table.current_bill:,}đ.")

                        if table.current_bill == 0:
                            print(f">> Bàn '{table.table_id}' hiện đã chuyển về trạng thái Đang trống.")

                except:
                    print("Vui lòng nhập số tiền là một số nguyên dương!")

        elif choice == "4":
            print("\n--- CẬP NHẬT THUẾ SUẤT VAT TOÀN NHÀ HÀNG ---")
            print(f"[HỆ THỐNG] Thuế suất VAT hiện tại là: {BistroTable._vat_rate * 100:.0f}%")

            try:
                rate = float(input("Nhập thuế suất VAT mới: "))
                BistroTable.update_vat_rate(rate)

            except:
                print("Tỷ lệ thuế không hợp lệ!")

        elif choice == "5":
            print("\n--- THANH TOÁN HÓA ĐƠN ---")

            table_id = input("Nhập mã bàn thanh toán: ").upper()

            table = find_table(table_id)

            if table:
                table.checkout()

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống điều phối bàn ăn Rikkei Bistro!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()


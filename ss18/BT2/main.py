
"""Chương trình menu dòng lệnh quản lý hạn dùng Pharmacity. Chạy: python main.py"""
from han_dung import make_lots, add_lot, sort_by_expiry, next_to_sell, expired


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - LÔ THUỐC THEO HẠN DÙNG =====")
    print("1. Xem lô theo hạn dùng")
    print("2. Nhập lô mới")
    print("3. Xuất lô hết hạn trước")
    print("4. Lô đã hết hạn tính đến ngày")
    print("5. Thoát")


def show_lots(lots):
    """Có sẵn. In từng lô "L04 | Siro ho | 2026-08-05"."""
    for code, drug, date in lots:
        print("%s | %s | %s" % (code, drug, date))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""

    # Khởi tạo danh sách lô thuốc
    lots = make_lots()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Xem danh sách lô theo hạn dùng
            result = sort_by_expiry(lots)
            show_lots(result)

        elif choice == "2":
            # Nhập thông tin lô mới
            code = input("Mã lô: ")
            drug = input("Tên thuốc: ")
            date_text = input("Hạn dùng (YYYY-MM-DD): ")

            try:
                new_code = add_lot(lots, code, drug, date_text)
                print("Đã nhập lô %s" % new_code)
            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "3":
            # Xuất lô có hạn dùng sớm nhất
            try:
                lot = next_to_sell(lots)
                print("Xuất lô %s (%s, hạn %s)" % (lot[0], lot[1], lot[2]))
            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "4":
            # Kiểm tra các lô hết hạn trước ngày nhập
            today_text = input("Nhập ngày kiểm tra (YYYY-MM-DD): ")

            try:
                result = expired(lots, today_text)

                if result:
                    show_lots(result)
                else:
                    print("Không có lô hết hạn")

            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "5":
            # Thoát chương trình
            print("Còn %d lô trong kho. Tạm biệt!" % len(lots))
            break

        else:
            # Xử lý lựa chọn không hợp lệ
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

"""Chương trình menu dòng lệnh thẻ thành viên WinMart. Chạy: python main.py"""
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel, normalize_phone


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    members = make_members()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            phone = input("Số điện thoại: ")
            try:
                points = find_member(members, phone)
                normalized = normalize_phone(phone)
                print(f"Thành viên {normalized}: {points} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            phone = input("Số điện thoại: ")
            try:
                normalized = register(members, phone)
                print(f"Đã đăng ký {normalized}, điểm: 0")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            phone = input("Số điện thoại: ")
            amount = input("Số tiền hóa đơn: ")
            try:
                earned, total = add_points(members, phone, amount)
                print(f"Cộng {earned} điểm. Tổng: {total} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            phone = input("Số điện thoại: ")
            points = input("Số điểm muốn đổi: ")
            try:
                remaining = redeem(members, phone, points)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            phone = input("Số điện thoại: ")
            try:
                removed_points = cancel(members, phone)
                normalized = normalize_phone(phone)
                print(f"Đã hủy thẻ {normalized} ({removed_points} điểm bị hủy)")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "6":
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()


"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ; lỗi in Lỗi: <thông báo>."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            print("\n----- XẾP LỊCH SUẤT CHIẾU -----")
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")

            mode = input("Chọn cách xem: ").strip()

            if mode == "1":
                sorted_shows, passes = sort_shows(shows, "gio")
            elif mode == "2":
                sorted_shows, passes = sort_shows(shows, "ghe")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue

            print("\n----- DANH SÁCH SUẤT CHIẾU -----")

            for show in sorted_shows:
                if show[3] == 0:
                    seats_text = "Hết vé"
                else:
                    seats_text = f"{show[3]} ghế trống"

                print(f"{show[0]} | {show[2]} | {show[1]} | {seats_text}")

            print(f"(xếp xong sau {passes} lượt)")

        elif choice == "2":
            code = input("Nhập mã suất: ")
            film = input("Nhập tên phim: ")
            time_text = input("Nhập giờ chiếu (HH:MM): ")
            seats_text = input("Nhập số ghế trống: ")

            try:
                result = add_show(shows, code, film, time_text, seats_text)
                print(f"Đã thêm suất {result}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            code = input("Nhập mã suất: ")
            qty_text = input("Nhập số vé cần đặt: ")

            try:
                remaining = book(shows, code, qty_text)
                print(f"Đặt vé thành công. Còn {remaining} ghế")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()

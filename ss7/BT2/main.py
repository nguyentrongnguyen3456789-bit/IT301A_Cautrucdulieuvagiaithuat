"""Chương trình menu dòng lệnh sơ đồ ghế CGV."""

from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Chạy menu và xử lý lựa chọn của người dùng."""
    hall = make_sample_hall()

    while True:
        show_menu()

        print("Chọn chức năng (1-5): ")
        choice = input().strip()

        if choice == "1":
            print(render(hall))

            free, total = free_count(hall)
            print(f"Còn trống {free}/{total} ghế")

        elif choice == "2":
            print("Ghế (ví dụ C5): ")
            seat = input()

            try:
                booked_seat = book(hall, seat)
                print(f"Đã đặt ghế {booked_seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            print("Ghế (ví dụ C5): ")
            seat = input()

            try:
                canceled_seat = cancel(hall, seat)
                print(f"Đã hủy ghế {canceled_seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("Số người: ")
            number = input()

            try:
                k = int(number)

                if not 1 <= k <= 10:
                    raise ValueError

                block = find_block(hall, k)

                if block is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    print(f"Gợi ý: {block[0]} đến {block[1]}")

            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")

        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

"""Chương trình menu FPT Play - Xem tiếp."""

from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    """In menu chính."""
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""
    shows = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem danh sách.
        if choice == "1":
            print(shows.to_text())
            print(f"Có {shows.count()} chương trình")

        # Chức năng 2: Mở một chương trình.
        elif choice == "2":
            title = input("Tên chương trình: ")

            try:
                removed_title = watch(shows, title)
                print(f"Đang xem: {title.strip()}.")

                if removed_title is not None:
                    print(f"Đã bỏ chương trình cũ nhất: {removed_title}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Xem tiếp.
        elif choice == "3":
            title = next_show(shows)

            if title is None:
                print("Danh sách Xem tiếp đang trống.")
            else:
                print(f"Tiếp tục xem: {title}")

        # Chức năng 4: Đánh dấu đã xem xong.
        elif choice == "4":
            title = input("Tên chương trình: ")

            try:
                finished_title = finish(shows, title)
                print(f"Đã xem xong {finished_title}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 5: Thoát.
        elif choice == "5":
            print("Hẹn gặp lại trên FPT Play!")
            break

        # Nhập lựa chọn không hợp lệ.
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

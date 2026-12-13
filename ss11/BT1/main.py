
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    print("\n========== ZALO DRAFT ==========")
    print("1. Xem tin nhắn")
    print("2. Gõ thêm từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    draft = Draft()

    type_word(draft, "Chào")
    type_word(draft, "anh")
    type_word(draft, "Hùng")

    print("Chào anh Hùng")

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            print("Tin nhắn:", draft.text())

        elif choice == "2":
            word = input("Từ: ")

            try:
                type_word(draft, word)
                print("Tin nhắn:", draft.text())
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "3":
            try:
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "4":
            try:
                action_type, word = undo(draft)
                print(
                    f'Đã hoàn tác ({action_type} "{word}"). '
                    f'Tin nhắn: {draft.text()}'
                )
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "5":
            try:
                action_type, word = redo(draft)
                print(
                    f'Đã làm lại ({action_type} "{word}"). '
                    f'Tin nhắn: {draft.text()}'
                )
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "6":
            print("Đã lưu bản nháp. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()

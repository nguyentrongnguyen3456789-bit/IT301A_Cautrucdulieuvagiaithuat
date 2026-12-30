"""Chương trình menu dòng lệnh báo cáo số vé Galaxy Cinema. Chạy: python main.py"""
from doanh_thu_rap import make_sales, check_day, build_prefix, tickets_between, average_between, add_day


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - SỐ VÉ THEO KHOẢNG NGÀY =====")
    print("1. Xem số vé từng ngày")
    print("2. Tổng vé trong khoảng ngày")
    print("3. Trung bình trong khoảng ngày")
    print("4. Thêm ngày mới")
    print("5. Thoát")


def ask_range(days):
    """Có sẵn. Hỏi ngày đầu, ngày cuối; trả (first, last)."""
    first = check_day(input("Từ ngày: "), days)
    return first, check_day(input("Đến ngày: "), days)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Mảng cộng dồn dựng MỘT lần khi bắt đầu."""
    sales = make_sales()
    prefix = build_prefix(sales)
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                for day, tickets in enumerate(sales, start=1):
                    print("Ngày %d: %d vé" % (day, tickets))
                print("Có %d ngày" % len(sales))
            elif choice == "2":
                first, last = ask_range(len(sales))
                total = tickets_between(prefix, first, last)
                print("Ngày %d đến %d: %d vé" % (first, last, total))
            elif choice == "3":
                first, last = ask_range(len(sales))
                average = average_between(prefix, first, last)
                print("Trung bình ngày %d đến %d: %.1f vé/ngày" % (first, last, average))
            elif choice == "4":
                day = add_day(sales, prefix, input("Số vé của ngày mới: "))
                print("Đã thêm ngày %d: %d vé" % (day, sales[-1]))
            elif choice == "5":
                # prefix[-1] chính là tổng vé của tất cả các ngày
                print("Tổng %d vé trong %d ngày. Tạm biệt!" % (prefix[-1], len(sales)))
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi: %s" % error)
        except (EOFError, KeyboardInterrupt):
            # Hết dữ liệu nhập hoặc bấm Ctrl+C: dừng êm, không in Traceback
            print()
            break


if __name__ == "__main__":
    main()

"""Chương trình menu dòng lệnh lịch khám Bệnh viện Tâm Anh. Chạy: python main.py"""
from lich_kham import make_visits, check_doctor, visits_of, add_visit


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_rows(rows, start):
    """Có sẵn. In từng dòng "2. BS104 | 08:30 | BN2002" với vị trí bắt đầu start."""
    for k, (doctor, time, patient) in enumerate(rows, start):
        print("%d. %s | %s | %s" % (k, doctor, time, patient))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    visits = make_visits()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()

            if choice == "1":
                show_rows(visits, 0)

            elif choice == "2":
                doctor = check_doctor(input("Mã bác sĩ: "))
                start, rows = visits_of(visits, doctor)
                if rows:
                    show_rows(rows, start)
                    end = start + len(rows) - 1  # vị trí của lượt cuối
                    print("%s: %d lượt khám, từ vị trí %d đến %d" % (doctor, len(rows), start, end))
                else:
                    print("%s: chưa có lượt khám (vị trí chèn %d)" % (doctor, start))

            elif choice == "3":
                doctor = input("Mã bác sĩ: ")
                time_text = input("Giờ khám (HH:MM): ")
                patient = input("Mã bệnh nhân: ")
                pos = add_visit(visits, doctor, time_text, patient)
                doctor, time_text, patient = visits[pos]  # lấy lại dữ liệu đã chuẩn hóa
                print("Đã thêm %s lúc %s ở vị trí %d" % (doctor, time_text, pos))

            elif choice == "4":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            print("Lỗi:", error)
        except (EOFError, KeyboardInterrupt):  # bấm Ctrl+D / Ctrl+C thì thoát bình thường
            print()
            break

    print("Lịch có %d lượt khám. Tạm biệt!" % len(visits))

if __name__ == "__main__":
    main()


"""Chương trình quản lý bảng doanh số TGDĐ Quận 7."""

from doanh_so import (
    make_staff,
    format_staff,
    find_staff,
    add_sales,
    remove_staff,
    ranking,
    best_and_worst,
    count_kpi,
    average_sales
)

# Khởi tạo bảng nhân viên.
staff = make_staff()

while True:
    # Hiển thị menu chính.
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")

    choice = input("Chọn chức năng (1-5): ").strip()

    # Kiểm tra lựa chọn menu chính.
    try:
        choice = int(choice)

        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        continue

    # Chức năng 1: Xem bảng doanh số.
    if choice == 1:
        if len(staff) == 0:
            print("Chưa có nhân viên nào.")

        else:
            print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
            view_choice = input("Chọn cách xem: ").strip()

            try:
                view_choice = int(view_choice)

                if view_choice == 1:
                    rows = staff

                    for i in range(len(rows)):
                        print(f"{i + 1}. {format_staff(rows[i])}")

                else:
                    if view_choice == 2:
                        rows = ranking(staff)

                        for i in range(len(rows)):
                            print(f"{i + 1}. {format_staff(rows[i])}")

                    else:
                        print("Lựa chọn không hợp lệ.")

            except ValueError:
                print("Lựa chọn không hợp lệ.")

    else:
        # Chức năng 2: Cập nhật nhân viên.
        if choice == 2:
            print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
            update_choice = input("Chọn chức năng: ").strip()

            try:
                update_choice = int(update_choice)

                if update_choice == 1:
                    code = input("Mã nhân viên: ")
                    amount_text = input("Doanh số đơn mới (triệu): ")

                    try:
                        s = add_sales(staff, code, amount_text)
                        print(f"Đã cập nhật: {format_staff(s)}")

                    except ValueError as error:
                        print(f"Lỗi: {error}")

                else:
                    if update_choice == 2:
                        code = input("Mã nhân viên cần xóa: ")

                        try:
                            s = remove_staff(staff, code)
                            print(
                                f"Đã xóa {s[0]} - {s[1]}. "
                                f"Còn {len(staff)} nhân viên."
                            )

                        except ValueError as error:
                            print(f"Lỗi: {error}")

                    else:
                        print("Lựa chọn không hợp lệ.")

            except ValueError:
                print("Lựa chọn không hợp lệ.")

        else:
            # Chức năng 3: Tìm cao nhất và thấp nhất.
            if choice == 3:
                if len(staff) == 0:
                    print("Chưa có nhân viên nào.")

                else:
                    best, worst = best_and_worst(staff)
                    print(f"Cao nhất: {format_staff(best)}")
                    print(f"Thấp nhất: {format_staff(worst)}")

            else:
                # Chức năng 4: Thống kê.
                if choice == 4:
                    if len(staff) == 0:
                        print("Chưa có nhân viên nào.")

                    else:
                        print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
                        stats_choice = input("Chọn thống kê: ").strip()

                        try:
                            stats_choice = int(stats_choice)

                            if stats_choice == 1:
                                threshold_text = input("Ngưỡng KPI (triệu): ")

                                try:
                                    count = count_kpi(staff, threshold_text)
                                    threshold = int(threshold_text.strip())

                                    print(
                                        f"Đạt KPI {threshold} triệu: "
                                        f"{count}/{len(staff)} nhân viên."
                                    )

                                except ValueError as error:
                                    print(f"Lỗi: {error}")

                            else:
                                if stats_choice == 2:
                                    average = average_sales(staff)
                                    average_text = f"{average:.1f}".replace(".", ",")

                                    print(
                                        f"Doanh số trung bình: "
                                        f"{average_text} triệu."
                                    )

                                else:
                                    print("Lựa chọn không hợp lệ.")

                        except ValueError:
                            print("Lựa chọn không hợp lệ.")

                else:
                    # Chức năng 5: Thoát chương trình.
                    if choice == 5:
                        print("Đã chốt bảng doanh số. Tạm biệt!")
                        break

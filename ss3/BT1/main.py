
"""Chương trình quản lý đơn hàng GHTK."""

from don_hang import (
    make_orders,
    money,
    format_order,
    total_cod,
    find_order,
    add_order,
    count_by_district
)


# Tạo danh sách đơn hàng ban đầu.
orders = make_orders()


while True:
    # Hiển thị menu.
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")

    choice = input("Chọn chức năng (1-5): ").strip()

    # Kiểm tra lựa chọn.
    try:
        choice = int(choice)

        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        continue

    # Chức năng 1: Xem danh sách đơn.
    if choice == 1:
        for i in range(len(orders)):
            print(f"{i + 1}. {format_order(orders[i])}")

        number, total = total_cod(orders)

        print(f"Tổng: {number} đơn, thu hộ {money(total)}")

    else:
        # Chức năng 2: Thêm đơn mới.
        if choice == 2:
            code = input("Nhập mã đơn: ")
            name = input("Nhập người nhận: ")
            district = input("Nhập quận: ")
            cod_text = input("Nhập tiền thu hộ: ")

            try:
                order = add_order(orders, code, name, district, cod_text)

                print(
                    f"Đã thêm đơn {order[0]}. "
                    f"Hiện có {len(orders)} đơn."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        else:
            # Chức năng 3: Tra cứu đơn theo mã.
            if choice == 3:
                code = input("Nhập mã đơn: ")

                order, steps = find_order(orders, code)

                if order is not None:
                    print(
                        f"Tìm thấy: {format_order(order)} "
                        f"(đã so sánh {steps} mã)."
                    )
                else:
                    code = code.strip().upper()

                    print(
                        f"Không tìm thấy đơn {code} "
                        f"(đã so sánh {steps} mã)."
                    )

            else:
                # Chức năng 4: Đếm đơn theo quận.
                if choice == 4:
                    district = input("Nhập tên quận: ").strip()

                    count = count_by_district(orders, district)

                    print(f"Quận {district} có {count} đơn.")

                else:
                    # Chức năng 5: Thoát.
                    if choice == 5:
                        print("Đã lưu ca làm việc. Tạm biệt!")
                        break

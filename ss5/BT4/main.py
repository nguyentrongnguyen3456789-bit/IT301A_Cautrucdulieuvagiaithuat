
"""Chương trình menu dòng lệnh tiền điện tổ dân phố."""

from tien_dien import (
    TIERS, make_customers, money, usage, bill,
    breakdown, total_bill, top_user, update_reading
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def view_menu(customers):
    """Menu phụ xem tiền điện."""

    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":

        # In tiền điện của tất cả các hộ.
        for customer in customers:
            kwh = usage(customer)
            amount = bill(kwh, TIERS)

            print(
                f"{customer[0]} | {customer[1]} | "
                f"{kwh} kWh | {money(amount)}"
            )

    elif choice == "2":

        code = input("Mã khách hàng: ").strip().upper()
        customer = None

        # Tìm hộ cần xem chi tiết.
        for item in customers:
            if item[0] == code:
                customer = item
                break

        if customer is None:
            print(f"Lỗi: Không có khách hàng {code}")
            return

        kwh = usage(customer)
        details = breakdown(kwh, TIERS)

        if not details:
            print("Tháng này không dùng điện.")
        else:
            for level, used, amount in details:
                print(
                    f"Bậc {level}: {used} kWh = {money(amount)}"
                )

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính."""

    customers = make_customers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(customers)

        elif choice == "2":

            code = input("Mã khách hàng: ")
            reading_text = input("Chỉ số mới: ")

            try:
                customer = update_reading(
                    customers, code, reading_text
                )

                kwh = usage(customer)
                amount = bill(kwh, TIERS)

                print(
                    f"Đã ghi {customer[0]}: "
                    f"{kwh} kWh, {money(amount)}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":

            amount = total_bill(customers, TIERS)

            print(
                f"Tổng tiền điện cả tổ: {money(amount)}"
            )

        elif choice == "4":

            customer = top_user(customers)

            if customer is not None:
                kwh = usage(customer)

                print(
                    f"Dùng nhiều nhất: {customer[0]} - "
                    f"{customer[1]} ({kwh} kWh)"
                )

        elif choice == "5":

            print("Đã chốt sổ ghi điện. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()

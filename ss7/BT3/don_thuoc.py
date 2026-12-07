"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity."""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. Đổi số tiền thành dạng có dấu chấm."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới vào cuối danh sách."""
    order_code = str(code).strip().upper()

    if (len(order_code) != 6 or order_code[:2] != "PC"
            or not order_code[2:].isascii()
            or not order_code[2:].isdigit()):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    try:
        amount = int(str(amount_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if (amount <= 0 or not str(amount_text).strip().isascii()
            or not str(amount_text).strip().isdigit()):
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [order_code, "MOI", amount]
    orders.append(order)

    return order


def cancel_order(orders, code):
    """Hủy tất cả đơn đang chờ có mã được nhập."""
    order_code = str(code).strip().upper()
    canceled = 0

    for order in orders:
        if order[0] == order_code and order[1] == "MOI":
            order[1] = "HUY"
            canceled += 1

    if canceled == 0:
        raise ValueError(f"Không có đơn {order_code} đang chờ")

    return canceled


def compact(orders):
    """Dồn đơn MOI lên đầu, giữ nguyên thứ tự của các đơn MOI."""
    write_index = 0
    assignments = 0

    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index], orders[read_index] = (
                    orders[read_index], orders[write_index]
                )
                assignments += 2

            write_index += 1

    return write_index, assignments


def drop_cancelled(orders):
    """Dồn đơn MOI lên đầu rồi cắt phần đuôi chứa đơn HUY."""
    write_index = 0

    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index] = orders[read_index]

            write_index += 1

    removed = len(orders) - write_index
    del orders[write_index:]

    return removed


def merge_duplicates(orders):
    """Gộp các đơn có cùng mã nằm liền nhau."""
    if len(orders) < 2:
        return 0

    write_index = 1

    for read_index in range(1, len(orders)):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]

            write_index += 1

    removed = len(orders) - write_index
    del orders[write_index:]

    return removed


def reverse_in_place(orders):
    """Đảo danh sách bằng cách đổi chỗ hai phần tử ở hai đầu."""
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1

"""Các hàm xử lý danh sách đơn hàng GHTK."""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Tạo bản sao danh sách đơn mẫu."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Định dạng số tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Hiển thị thông tin một đơn hàng."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Tính số đơn và tổng tiền thu hộ."""
    total = 0

    for order in orders:
        total += order[3]

    return len(orders), total


def find_order(orders, code):
    """Tìm đơn theo mã và đếm số lần so sánh."""
    code = str(code).strip().upper()
    steps = 0

    for order in orders:
        steps += 1

        if order[0].upper() == code:
            return order, steps

    return None, steps


def add_order(orders, code, name, district, cod_text):
    """Kiểm tra dữ liệu và thêm đơn mới."""
    code = str(code).strip().upper()
    name = str(name).strip()
    district = str(district).strip()
    cod_text = str(cod_text).strip()

    # Kiểm tra mã đơn.
    if code == "":
        raise ValueError("Mã đơn không được để trống")

    # Kiểm tra mã đã tồn tại.
    for order in orders:
        if order[0].upper() == code:
            raise ValueError(f"Mã đơn {code} đã tồn tại")

    # Kiểm tra người nhận và quận.
    if name == "":
        raise ValueError("Người nhận không được để trống")

    if district == "":
        raise ValueError("Quận không được để trống")

    # Kiểm tra tiền thu hộ.
    if not cod_text.isdecimal():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    cod = int(cod_text)

    # Tạo đơn hàng mới.
    new_order = [code, name, district, cod]
    orders.append(new_order)

    return new_order


def count_by_district(orders, district):
    """Đếm số đơn thuộc một quận."""
    district = str(district).strip().lower()
    count = 0

    for order in orders:
        if order[2].strip().lower() == district:
            count += 1

    return count

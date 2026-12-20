"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (
        ("0912345678", "PARA x2, VITC x1"),
        ("0987654321", "AMOX x1"),
        ("0912345678", "VITC x3")
    ):
        add_order(book, phone, items)
    return book


def normalize_phone(phone_text):
    """Bỏ khoảng trắng trong số điện thoại."""
    return "".join(str(phone_text).split())


def validate_phone(phone_text):
    """Kiểm tra số điện thoại gồm 10 chữ số và bắt đầu bằng 0."""
    phone = normalize_phone(phone_text)

    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    return phone


def parse_items(text):
    """Chuyển chuỗi thuốc thành list (mã thuốc, số lượng)."""
    items = []
    seen = set()

    # Tách từng dòng thuốc bằng dấu phẩy.
    parts = str(text).split(",")

    for part in parts:
        line = part.strip()

        # Dòng thuốc phải có dạng MÃ x SỐ_LƯỢNG.
        words = line.split()

        if len(words) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        medicine_code = words[0].upper()
        quantity_text = words[1]

        # Kiểm tra mã thuốc gồm 2 đến 8 chữ cái hoặc chữ số.
        if not (2 <= len(medicine_code) <= 8 and medicine_code.isalnum()):
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        # Kiểm tra phần x và số lượng.
        if len(quantity_text) < 2 or quantity_text[0].lower() != "x":
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        number_text = quantity_text[1:]

        if not number_text.isdigit():
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        quantity = int(number_text)

        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        # Không cho phép một mã thuốc xuất hiện hai lần.
        if medicine_code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine_code}")

        seen.add(medicine_code)
        items.append((medicine_code, quantity))

    if not items:
        raise ValueError(f"Dòng thuốc sai dạng: {str(text).strip()}")

    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới và trả về mã đơn DTxxxx."""
    # Kiểm tra dữ liệu trước khi cấp mã đơn.
    phone = validate_phone(phone_text)
    items = parse_items(items_text)

    order_id = f"DT{book['next']:04d}"

    # Lưu thông tin đơn theo mã đơn.
    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }

    # Gom mã đơn theo số điện thoại bằng setdefault.
    book["by_phone"].setdefault(phone, []).append(order_id)

    # Chỉ tăng mã sau khi đơn đã hợp lệ và được lưu.
    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """Trả về danh sách mã đơn của khách theo thứ tự tạo."""
    phone = validate_phone(phone_text)

    if phone not in book["by_phone"] or not book["by_phone"][phone]:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return book["by_phone"][phone].copy()


def top_medicine(book, phone_text):
    """Trả về thuốc có tổng số lượng mua nhiều nhất."""
    phone = validate_phone(phone_text)

    if phone not in book["by_phone"] or not book["by_phone"][phone]:
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}

    # Chỉ duyệt các đơn của khách đang tra cứu.
    for order_id in book["by_phone"][phone]:
        order = book["orders"][order_id]

        for medicine_code, quantity in order["items"]:
            if medicine_code not in totals:
                totals[medicine_code] = 0

            totals[medicine_code] += quantity

    # Dict giữ thứ tự thêm. Chỉ thay kết quả khi gặp số lượng lớn hơn,
    # vì vậy nếu bằng nhau sẽ giữ thuốc xuất hiện trước.
    best_medicine = None
    best_quantity = 0

    for medicine_code, quantity in totals.items():
        if quantity > best_quantity:
            best_medicine = medicine_code
            best_quantity = quantity

    return best_medicine, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn và trả về số điện thoại của đơn."""
    order_id = str(order_text).strip().upper()

    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    # Lấy thông tin đơn trước khi xóa.
    phone = book["orders"][order_id]["phone"]

    # Xóa đơn khỏi dict orders.
    del book["orders"][order_id]

    # Xóa mã đơn khỏi danh sách của khách.
    book["by_phone"][phone].remove(order_id)

    # Nếu khách không còn đơn nào thì xóa khóa của khách.
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone
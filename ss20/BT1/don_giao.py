"""Lịch giao đơn thuốc trong ngày của Long Châu: hai kho đã xếp theo giờ, trộn thành một lịch giao chung."""


def make_sources():
    """Có sẵn. Dữ liệu mẫu: hai kho, mỗi kho là list các cặp (giờ giao, mã đơn) đã xếp theo giờ."""
    store_a = [("08:00", "LC1001"), ("09:30", "LC1003"), ("11:15", "LC1006")]
    store_b = [("07:45", "LC1002"), ("09:30", "LC1004"), ("10:00", "LC1005"), ("13:20", "LC1007")]
    return store_a, store_b


def check_time(text):
    """Có sẵn. Giờ giao dạng HH:MM từ 06:00 đến 22:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "22:00":
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")
    return t


def check_code(code):
    """Mã đơn dạng LC và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    normalized_code = code.strip().upper()
    digits = normalized_code[2:]
    # Chỉ nhận chữ số 0-9 (isdigit() còn nhận cả ký tự như "²")
    if len(normalized_code) != 6 or not normalized_code.startswith("LC") \
            or not all(char in "0123456789" for char in digits):
        raise ValueError("Mã đơn phải có dạng LC và 4 chữ số")
    return normalized_code


def add_order(store, other, code, time_text):
    """Thêm đơn vào cuối kho store (other là kho còn lại, để kiểm tra trùng mã); trả mã đã chuẩn hóa.

    Kho phải luôn đã xếp theo giờ: giờ mới không được sớm hơn đơn cuối của kho.
    """
    new_code = check_code(code)
    # Mã không được trùng ở cả hai kho
    for orders in (store, other):
        for _, old_code in orders:
            if old_code == new_code:
                raise ValueError("Mã đơn đã có: " + new_code)
    new_time = check_time(time_text)
    # Chuỗi HH:MM cùng độ dài nên so sánh chuỗi đúng thứ tự thời gian
    if store and new_time < store[-1][0]:
        raise ValueError("Giờ giao không được sớm hơn đơn cuối của kho (%s)" % store[-1][0])
    store.append((new_time, new_code))
    return new_code


def merge_orders(store_a, store_b):
    """Trộn hai kho thành list MỚI theo giờ; cùng giờ thì đơn của kho A trước; trả (list, số phép so sánh).

    Tự viết phép trộn bằng hai chỉ số, không dùng hàm sắp xếp có sẵn; không sửa hai kho.
    Mỗi lần so giờ của hai đơn tính 1 phép so sánh; phần nối đuôi không tính.
    """
    merged = []
    i = 0  # vị trí đang xét ở kho A
    j = 0  # vị trí đang xét ở kho B
    compare_count = 0
    while i < len(store_a) and j < len(store_b):
        compare_count += 1
        # <= để khi cùng giờ thì đơn kho A đi trước
        if store_a[i][0] <= store_b[j][0]:
            merged.append(store_a[i])
            i += 1
        else:
            merged.append(store_b[j])
            j += 1
    # Một kho đã hết: nối phần còn lại của kho kia, không cần so sánh
    merged.extend(store_a[i:])
    merged.extend(store_b[j:])
    return merged, compare_count


def earliest(store_a, store_b, k_text):
    """k đơn giao sớm nhất của lịch chung (k từ 1 đến tổng số đơn)."""
    total = len(store_a) + len(store_b)
    text = k_text.strip()
    if not text.isdecimal() or not 1 <= int(text) <= total:
        raise ValueError("Số đơn phải từ 1 đến %d" % total)
    merged, _ = merge_orders(store_a, store_b)
    return merged[:int(text)]


"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Tìm nhân viên theo mã hoặc trả về None."""
    code = str(code).strip().upper()

    for s in staff:
        if s[0].upper() == code:
            return s

    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên."""
    code = str(code).strip().upper()

    s = find_staff(staff, code)

    if s is None:
        raise ValueError(f"Không có nhân viên {code}")

    amount = parse_positive(
        amount_text,
        "Doanh số phải là số nguyên dương"
    )

    s[2] += amount
    return s


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc."""
    code = str(code).strip().upper()

    s = find_staff(staff, code)

    if s is None:
        raise ValueError(f"Không có nhân viên {code}")

    staff.remove(s)
    return s


def ranking(staff):
    """Tạo bảng xếp hạng mới, không thay đổi bảng gốc."""
    return sorted(staff, key=lambda s: s[2], reverse=True)


def best_and_worst(staff):
    """Tìm cao nhất và thấp nhất trong một lượt duyệt."""
    if len(staff) == 0:
        return None, None

    best = staff[0]
    worst = staff[0]

    for i in range(1, len(staff)):
        s = staff[i]

        if s[2] > best[2]:
            best = s

        if s[2] < worst[2]:
            worst = s

    return best, worst


def count_kpi(staff, threshold_text):
    """Đếm số nhân viên có doanh số đạt hoặc vượt KPI."""
    threshold = parse_positive(
        threshold_text,
        "Ngưỡng KPI phải là số nguyên dương"
    )

    count = 0

    for s in staff:
        if s[2] >= threshold:
            count += 1

    return count


def average_sales(staff):
    """Tính doanh số trung bình hoặc trả về None khi bảng rỗng."""
    if len(staff) == 0:
        return None

    total = 0

    for s in staff:
        total += s[2]

    return total / len(staff)

"""Các hàm nghiệp vụ quản lý thẻ thành viên WinMart."""


def normalize_phone(phone):
    """Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return str(phone).replace(" ", "").replace(".", "").strip()


def validate_phone(phone):
    """Chuẩn hóa và kiểm tra số điện thoại hợp lệ."""
    normalized = normalize_phone(phone)
    if len(normalized) != 10 or not normalized.startswith("0") or not normalized.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return normalized


def make_members():
    """Tạo dict thành viên mẫu: số điện thoại -> số điểm."""
    return {
        "0912345678": 120,
        "0987654321": 35,
        "0901112223": 0,
        "0933444555": 480,
    }


def find_member(members, phone):
    """Trả về số điểm của thành viên theo số điện thoại."""
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")
    return members[normalized]


def register(members, phone):
    """Đăng ký thành viên mới với 0 điểm."""
    normalized = validate_phone(phone)
    if normalized in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[normalized] = 0
    return normalized


def add_points(members, phone, amount):
    """Tích điểm theo hóa đơn; trả về (điểm cộng, tổng điểm mới)."""
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")

    amount_text = str(amount).strip()
    if not amount_text.isdigit() or int(amount_text) < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")

    earned = int(amount_text) // 1000
    members[normalized] += earned
    return earned, members[normalized]


def redeem(members, phone, points):
    """Đổi điểm; trả về số điểm còn lại."""
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")

    points_text = str(points).strip()
    if not points_text.isdigit() or int(points_text) <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")

    points_value = int(points_text)
    current_points = members[normalized]
    if points_value > current_points:
        raise ValueError(f"Không đủ điểm (hiện có {current_points})")

    members[normalized] -= points_value
    return members[normalized]


def cancel(members, phone):
    """Hủy thẻ và trả về số điểm bị hủy."""
    normalized = validate_phone(phone)
    if normalized not in members:
        raise ValueError(f"Không có thành viên {normalized}")

    return members.pop(normalized)

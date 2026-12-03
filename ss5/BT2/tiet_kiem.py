
"""Nghiệp vụ tính tiết kiệm tích lũy (lãi nhập gốc hằng tháng) của Techcombank.

Tiền tính bằng đồng (số nguyên). Lãi suất lưu bằng điểm cơ bản một năm.
Lãi một tháng = số dư * lãi suất // 120000.
"""

MAX_MONTHS = 600


def money(amount):
    """Có sẵn. Định dạng tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    """Có sẵn. Kiểm tra số tiền gửi."""
    text = text.strip()
    if not text.isdigit() or not 1000000 <= int(text) <= 10000000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000")
    return int(text)


def parse_rate(text):
    """Có sẵn. Kiểm tra và đổi lãi suất sang điểm cơ bản."""
    message = "Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân"
    text = text.strip().replace(",", ".")
    whole, _, frac = text.partition(".")

    if not whole.isdigit() or len(frac) > 2 or (frac and not frac.isdigit()):
        raise ValueError(message)

    value = int(whole) * 100 + int((frac + "00")[:2])

    if value > 2000:
        raise ValueError(message)

    return value


def balance_after(principal, rate_bp, months):
    """Tính số dư sau n tháng bằng đệ quy."""

    # Trường hợp cơ sở: không còn tháng nào.
    if months <= 0:
        return principal

    # Tính lãi tháng hiện tại.
    interest = principal * rate_bp // 120000
    new_balance = principal + interest

    # Gọi lại hàm với số dư mới và giảm số tháng.
    return balance_after(new_balance, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    """Tìm số tháng cần thiết để đạt mục tiêu bằng đệ quy."""

    # Trường hợp cơ sở: đã đạt mục tiêu.
    if principal >= target:
        return months

    # Nếu tiền lãi bằng 0 thì số dư không thể tăng.
    interest = principal * rate_bp // 120000

    if interest == 0:
        raise ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")

    # Nếu đã đủ 600 tháng mà chưa đạt mục tiêu.
    if months >= MAX_MONTHS:
        raise ValueError("Cần hơn 600 tháng để đạt mục tiêu")

    # Cộng lãi vào gốc và chuyển sang tháng tiếp theo.
    new_balance = principal + interest

    return months_to_reach(new_balance, rate_bp, target, months + 1)


def yearly_table(principal, rate_bp, years):
    """Tạo danh sách số dư cuối mỗi năm bằng đệ quy."""

    # Trường hợp cơ sở: không còn năm nào.
    if years <= 0:
        return []

    # Tính số dư sau 12 tháng.
    year_balance = balance_after(principal, rate_bp, 12)

    # Ghép số dư năm hiện tại với kết quả các năm tiếp theo.
    return [year_balance] + yearly_table(
        year_balance, rate_bp, years - 1
    )

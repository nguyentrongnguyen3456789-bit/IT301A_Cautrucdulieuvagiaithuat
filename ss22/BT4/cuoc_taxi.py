"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km: đến 1 km, đến 10 km, đến 30 km, trên 30 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}  # đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Loại xe "4" hoặc "7"; trả chuỗi đã bỏ khoảng trắng."""
    car = text.strip()
    if car not in RATES:  # RATES chỉ có 2 khóa là "4" và "7"
        raise ValueError("Loại xe phải là 4 hoặc 7")
    return car


def parse_km(text):
    """Đọc quãng đường "12.5" (tối đa một chữ số thập phân, 0.1 đến 999.9); trả số nguyên theo đơn vị 0,1 km."""
    error = "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"

    # Tách phần nguyên và phần thập phân, ví dụ "12.5" -> "12", ".", "5"
    whole, dot, decimal = text.strip().partition(".")
    if dot == "":
        decimal = "0"  # không có dấu chấm thì xem như ".0"

    # Phần nguyên phải là chữ số, phần thập phân phải là đúng 1 chữ số
    if not (text.isascii() and whole.isdigit() and len(decimal) == 1 and decimal.isdigit()):
        raise ValueError(error)

    tenths = int(whole) * 10 + int(decimal)  # đổi sang đơn vị 0,1 km
    if not 1 <= tenths <= 9999:
        raise ValueError(error)
    return tenths


def tier_of(tenths):
    """Bậc (0 đến 3) của quãng đường; ngưỡng thuộc bậc dưới ("đến 10 km" gồm 10 km). Dùng bisect, không if."""
    return bisect_left(LIMITS, tenths)  # bằng đúng ngưỡng thì vẫn ở bậc dưới


def fare(car, tenths):
    """Cước lũy tiến (đồng): mỗi bậc tính phần quãng đường nằm trong bậc đó nhân đơn giá của bậc."""
    rates = RATES[car]
    tier = tier_of(tenths)  # bậc cuối cùng mà chuyến đi chạm tới
    total = 0
    low = 0  # điểm bắt đầu của bậc đang tính

    # Các bậc trước bậc cuối: đi hết cả bậc
    for k in range(tier):
        total += (LIMITS[k] - low) * rates[k] // 10
        low = LIMITS[k]

    # Bậc cuối: chỉ tính phần còn lại
    total += (tenths - low) * rates[tier] // 10
    return total


def many_trips(car, text):
    """Đọc "12.5; 0.8; 31" (bỏ phần rỗng); trả list (quãng đường, bậc, cước). Sai một chuyến thì báo "Chuyến thứ <k>: <lỗi>"."""
    parts = [part for part in text.split(";") if part.strip()]
    if not parts:
        raise ValueError("Chưa nhập chuyến nào")

    rows = []
    for k, part in enumerate(parts, 1):  # k đánh số chuyến từ 1
        try:
            tenths = parse_km(part)
        except ValueError as error:
            raise ValueError("Chuyến thứ %d: %s" % (k, error))
        rows.append((tenths, tier_of(tenths), fare(car, tenths)))
    return rows

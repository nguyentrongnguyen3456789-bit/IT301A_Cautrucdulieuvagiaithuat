
"""Nghiệp vụ tính tiền điện bậc thang cho một tổ dân phố, Điện lực EVN Hà Nội.

Mỗi hộ là một list: [mã khách hàng, tên chủ hộ, chỉ số cũ, chỉ số mới].
Điện tiêu thụ = chỉ số mới - chỉ số cũ.
Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

TIERS = [(50, 1893), (50, 1956), (100, 2271),
         (100, 2860), (100, 3197), (None, 3302)]

SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> 505.350đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tính tiền điện theo bậc bằng đệ quy."""

    # Trường hợp cơ sở: không dùng điện hoặc hết bậc.
    if kwh <= 0 or not tiers:
        return 0

    limit, price = tiers[0]

    # Bậc cuối không giới hạn số điện.
    if limit is None:
        return kwh * price

    # Tính số điện thuộc bậc hiện tại.
    used = min(kwh, limit)
    current_bill = used * price

    # Tính tiếp phần điện còn lại ở bậc sau.
    return current_bill + bill(kwh - used, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """Trả về danh sách chi tiết tiền điện từng bậc."""

    # Trường hợp cơ sở: không còn điện hoặc hết bậc.
    if kwh <= 0 or not tiers:
        return []

    limit, price = tiers[0]

    # Bậc cuối nhận toàn bộ số điện còn lại.
    if limit is None:
        used = kwh
    else:
        used = min(kwh, limit)

    result = []

    # Chỉ thêm bậc nếu có sử dụng điện.
    if used > 0:
        result.append((level, used, used * price))

    # Gọi đệ quy để tính các bậc tiếp theo.
    return result + breakdown(
        kwh - used, tiers[1:], level + 1
    )


def total_bill(customers, tiers):
    """Tính tổng tiền điện của tất cả hộ bằng đệ quy."""

    # Trường hợp cơ sở: danh sách hộ đã hết.
    if not customers:
        return 0

    # Tính tiền điện của hộ đầu tiên.
    first_bill = bill(usage(customers[0]), tiers)

    # Cộng với tổng tiền của các hộ còn lại.
    return first_bill + total_bill(customers[1:], tiers)


def top_user(customers):
    """Tìm hộ dùng nhiều điện nhất, bằng nhau lấy hộ trước."""

    # Trường hợp cơ sở: không có hộ nào.
    if not customers:
        return None

    # Trường hợp chỉ còn một hộ.
    if len(customers) == 1:
        return customers[0]

    # Tìm hộ dùng nhiều điện nhất trong phần còn lại.
    best_rest = top_user(customers[1:])

    # Nếu bằng nhau thì giữ hộ đứng trước.
    if usage(customers[0]) >= usage(best_rest):
        return customers[0]

    return best_rest


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho hộ có mã code, trả về hộ đó.

    Lỗi:
    - Không có khách hàng <MÃ>
    - Chỉ số phải là số nguyên không âm
    - Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)
    """

    customer_code = code.strip().upper()

    # Tìm hộ theo mã khách hàng.
    customer = None

    for item in customers:
        if item[0] == customer_code:
            customer = item
            break

    if customer is None:
        raise ValueError(f"Không có khách hàng {customer_code}")

    # Kiểm tra chỉ số mới có phải số nguyên không âm.
    text = reading_text.strip()

    if not text.isdecimal():
        raise ValueError("Chỉ số phải là số nguyên không âm")

    new_reading = int(text)

    # Chỉ số mới không được nhỏ hơn chỉ số cũ.
    if new_reading < customer[2]:
        raise ValueError(
            f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({customer[2]})"
        )

    # Chỉ cập nhật khi tất cả dữ liệu hợp lệ.
    customer[3] = new_reading

    return customer

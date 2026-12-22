
"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Kiểm tra ngày hợp lệ, trả về chuỗi đã bỏ khoảng trắng."""

    date_text = text.strip()

    # Kiểm tra định dạng YYYY-MM-DD
    if len(date_text) != 10:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    if date_text[4] != "-" or date_text[7] != "-":
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year_text = date_text[:4]
    month_text = date_text[5:7]
    day_text = date_text[8:10]

    if not (year_text.isdigit() and month_text.isdigit() and day_text.isdigit()):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year = int(year_text)
    month = int(month_text)
    day = int(day_text)

    # Kiểm tra giới hạn năm, tháng và ngày
    if year < 2020 or year > 2040:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    if month < 1 or month > 12:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    if day < 1 or day > 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    return date_text


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""

    # Chuẩn hóa thông tin nhập vào
    code = code.strip().upper()
    drug = drug.strip()

    # Kiểm tra mã lô
    if not code:
        raise ValueError("Mã lô không được để trống")

    for lot in lots:
        if lot[0] == code:
            raise ValueError("Mã lô đã có: " + code)

    # Kiểm tra tên thuốc
    if not drug:
        raise ValueError("Tên thuốc không được để trống")

    # Kiểm tra hạn dùng
    date_text = check_date(date_text)

    # Thêm lô mới vào cuối danh sách
    lots.append([code, drug, date_text])

    return code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""

    # Tạo danh sách mới, không thay đổi danh sách ban đầu
    result = [lot[:] for lot in lots]

    # Sắp xếp bằng Insertion Sort
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        # So sánh hạn dùng, nếu bằng nhau thì so sánh mã lô
        while j >= 0 and (
            result[j][2] > current[2]
            or (
                result[j][2] == current[2]
                and result[j][0] > current[0]
            )
        ):
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""

    if not lots:
        raise ValueError("Kho trống")

    # Tìm lô có hạn dùng sớm nhất
    min_index = 0

    for i in range(1, len(lots)):
        if (
            lots[i][2] < lots[min_index][2]
            or (
                lots[i][2] == lots[min_index][2]
                and lots[i][0] < lots[min_index][0]
            )
        ):
            min_index = i

    # Lấy lô ra khỏi kho
    result = lots.pop(min_index)

    return result


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""

    # Kiểm tra ngày cần đối chiếu
    today = check_date(today_text)

    # Lọc các lô đã hết hạn
    result = []

    for lot in lots:
        if lot[2] < today:
            result.append(lot[:])

    # Sắp xếp kết quả theo hạn dùng
    return sort_by_expiry(result)

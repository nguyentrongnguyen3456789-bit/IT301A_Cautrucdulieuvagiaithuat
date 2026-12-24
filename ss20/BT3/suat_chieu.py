"""Lịch suất chiếu trong ngày của CGV: xem theo nhiều tiêu chí bằng sorted và khóa tuple, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã, phim, giờ, phòng, ghế trống] theo thứ tự lên lịch."""
    return [["S01", "Lật Mặt 8", "19:30", 3, 42], ["S02", "Doraemon", "09:15", 1, 120],
            ["S03", "Lật Mặt 8", "09:15", 2, 42], ["S04", "Mai", "21:50", 1, 0],
            ["S05", "Doraemon", "14:00", 2, 80], ["S06", "Mai", "19:30", 1, 42]]


def check_criterion(text):
    """Tiêu chí "1" (giờ), "2" (ghế trống), "3" (phim); trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    criterion = text.strip()
    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return criterion


def sort_shows(shows, criterion):
    """List MỚI các suất xếp theo tiêu chí (một lần sorted với khóa tuple, không dùng reverse; không sửa shows).

    "1": giờ tăng, cùng giờ thì phòng tăng.
    "2": ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng.
    "3": tên phim A-Z, cùng phim thì giờ tăng.
    """
    # Mỗi suất: [mã, phim, giờ, phòng, ghế trống]
    keys = {
        "1": lambda show: (show[2], show[3]),
        "2": lambda show: (-show[4], show[2], show[3]),  # dấu trừ: ghế nhiều đứng trước
        "3": lambda show: (show[1], show[2]),
    }
    return sorted(shows, key=keys[check_criterion(criterion)])


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    show_code = code.strip().upper()
    for show in shows:
        if show[0] == show_code:
            return show
    raise ValueError("Không có suất " + show_code)


def book(shows, code, seats_text):
    """Đặt vé: trừ số ghế trống của suất; trả (mã, ghế còn lại)."""
    show = find_show(shows, code)
    free_seats = show[4]
    if free_seats == 0:
        raise ValueError("Suất %s đã hết vé" % show[0])
    text = seats_text.strip()
    if not text.isdecimal() or not 1 <= int(text) <= free_seats:
        raise ValueError("Số vé phải từ 1 đến %d" % free_seats)
    show[4] -= int(text)
    return show[0], show[4]


def still_open(shows):
    """List MỚI các suất còn ghế trống, xếp như tiêu chí "1"."""
    return [show for show in sort_shows(shows, "1") if show[4] > 0]

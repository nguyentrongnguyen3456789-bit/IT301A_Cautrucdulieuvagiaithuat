"""Lịch khám trong ngày của Bệnh viện Tâm Anh: list xếp theo (mã bác sĩ, giờ); tra mọi lượt khám của một bác sĩ bằng tìm kiếm nhị phân."""


def make_visits():
    """Có sẵn. Dữ liệu mẫu: list (mã bác sĩ, giờ khám, mã bệnh nhân) đã xếp theo (mã bác sĩ, giờ)."""
    return [("BS101", "08:00", "BN2001"), ("BS101", "09:30", "BN2005"), ("BS104", "08:30", "BN2002"),
            ("BS104", "10:00", "BN2006"), ("BS104", "14:00", "BN2009"), ("BS108", "07:30", "BN2003"),
            ("BS112", "08:00", "BN2004"), ("BS112", "13:30", "BN2008")]


def check_time(text):
    """Có sẵn. Giờ khám dạng HH:MM từ 07:00 đến 17:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t


def check_doctor(code):
    """Mã bác sĩ dạng BS và 3 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    code = code.strip().upper()  # bỏ khoảng trắng thừa, đổi sang chữ hoa
    if not (len(code) == 5 and code.isascii() and code[:2] == "BS" and code[2:].isdigit()):
        raise ValueError("Mã bác sĩ phải có dạng BS và 3 chữ số")
    return code


def check_patient(code):
    """Mã bệnh nhân dạng BN và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    code = code.strip().upper()
    if not (len(code) == 6 and code.isascii() and code[:2] == "BN" and code[2:].isdigit()):
        raise ValueError("Mã bệnh nhân phải có dạng BN và 4 chữ số")
    return code


def first_position(visits, doctor):
    """Vị trí đầu tiên i có visits[i][0] >= doctor (len(visits) nếu không có). Tự viết, không dùng bisect."""
    lo = 0
    hi = len(visits)  # hi = len(visits) để trả được vị trí cuối lịch
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] >= doctor:
            hi = mid  # mid có thể là đáp án, tìm tiếp bên trái
        else:
            lo = mid + 1  # mid còn nhỏ hơn, tìm bên phải
    return lo


def after_last(visits, doctor):
    """Vị trí đầu tiên i có visits[i][0] > doctor (ngay sau lượt cuối của bác sĩ). Tự viết, không dùng bisect."""
    lo = 0
    hi = len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] > doctor:  # chỉ khác first_position ở dấu > (thay cho >=)
            hi = mid
        else:
            lo = mid + 1
    return lo


def visits_of(visits, doctor):
    """Trả (vị trí đầu, list MỚI các lượt khám của bác sĩ theo giờ); không duyệt cả list."""
    start = first_position(visits, doctor)
    end = after_last(visits, doctor)
    return start, visits[start:end]  # cắt list tạo ra list mới, lịch gốc không đổi


def add_visit(visits, doctor, time_text, patient):
    """Chèn lượt khám vào đúng chỗ theo (mã bác sĩ, giờ); trả vị trí đã chèn. Bác sĩ đã có lịch cùng giờ thì báo lỗi."""
    # Kiểm tra dữ liệu trước, sai thì ValueError và lịch không bị thay đổi
    doctor = check_doctor(doctor)
    time_text = check_time(time_text)
    patient = check_patient(patient)

    # Đoạn lượt khám của bác sĩ là từ start đến end - 1
    start = first_position(visits, doctor)
    end = after_last(visits, doctor)

    # Tìm nhị phân theo giờ trong đoạn đó: vị trí đầu tiên có giờ >= time_text
    lo = start
    hi = end
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][1] >= time_text:
            hi = mid
        else:
            lo = mid + 1

    # lo < end nghĩa là lo vẫn thuộc bác sĩ này, khi đó mới so giờ
    if lo < end and visits[lo][1] == time_text:
        raise ValueError("Bác sĩ %s đã có lịch lúc %s" % (doctor, time_text))

    visits.insert(lo, (doctor, time_text, patient))
    return lo

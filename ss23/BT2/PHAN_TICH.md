# Phân tích lỗi: ghép hai phòng vừa đúng ngân sách

List giá dùng khi chạy tay: `[450, 520, 610, 700, 780, 890, 950]`

## 1. Chạy tay mã hiện tại (ngân sách 1040)

Cột `steps` là giá trị sau khi vòng đó chạy xong.

| Vòng | lo | hi | Tổng | steps | Quyết định |
|---|---|---|---|---|---|
| 1 | 0 | 6 | 450 + 950 = 1400 | 1 | lớn hơn, hi = 5 |
| 2 | 0 | 5 | 450 + 890 = 1340 | 2 | lớn hơn, hi = 4 |
| 3 | 0 | 4 | 450 + 780 = 1230 | 3 | lớn hơn, hi = 3 |
| 4 | 0 | 3 | 450 + 700 = 1150 | 4 | lớn hơn, hi = 2 |
| 5 | 0 | 2 | 450 + 610 = 1060 | 5 | lớn hơn, hi = 1 |
| 6 | 0 | 1 | 450 + 520 = 970 | 6 | nhỏ hơn, lo = 1 |
| 7 | 1 | 1 | 520 + 520 = 1040 | 6 | bằng, trả (1, 1) |

Vòng đáng lẽ không được chạy: **vòng 7**, vì `lo == hi`. Số 6 bước in ra trông đúng chỉ do vòng 7 trả về trước khi đếm.

## 2. Lỗi ghép một phòng với chính nó

- **Dòng lỗi:** `while lo <= hi:`. Sửa thành `while lo < hi:`.
- **Trái với B2:** hai con trỏ đã gặp nhau thì phải báo không có. Điều kiện `<=` vẫn cho tính tổng khi chúng gặp nhau. Trường hợp `[700]` với ngân sách 1400 trả (0, 0) cũng do dòng này.
- **Vì sao 1310 không lộ lỗi:** cặp đúng (2, 3) được tìm thấy khi `lo < hi`, hàm trả về trước khi hai con trỏ kịp gặp nhau.

## 3. Lỗi thiếu bước ở lần tìm thấy

- **Dòng lỗi:** `steps += 1` đứng sau khối `if total == budget: return ...`, nên lần tính tổng tìm thấy cặp không được đếm.
- **Trái với B3:** tính tổng xong phải tăng số bước rồi mới so sánh và trả kết quả. Sửa bằng cách đưa `steps += 1` lên ngay sau dòng tính `total`.

## 4. Vì sao trường hợp không có cặp lại thừa một bước

Nguyên nhân là **lỗi `lo <= hi` ở mục 2**, không phải vị trí lệnh đếm. Với 7 phòng, hai con trỏ gặp nhau sau 6 lần dịch. Mã cũ chạy thêm vòng thứ 7 với `lo == hi`; tổng không bằng ngân sách nên `steps` được tăng lên 7.

- Ngân sách 2000: vòng thừa là `lo = hi = 6`, tổng 950 + 950 = 1900.
- Ngân sách 800: vòng thừa là `lo = hi = 0`, tổng 450 + 450 = 900.

## 5. Chạy tay sau khi sửa (ngân sách 1310)

| Bước | lo | hi | Tổng | Quyết định |
|---|---|---|---|---|
| 1 | 0 | 6 | 450 + 950 = 1400 | lớn hơn, hi = 5 |
| 2 | 0 | 5 | 450 + 890 = 1340 | lớn hơn, hi = 4 |
| 3 | 0 | 4 | 450 + 780 = 1230 | nhỏ hơn, lo = 1 |
| 4 | 1 | 4 | 520 + 780 = 1300 | nhỏ hơn, lo = 2 |
| 5 | 2 | 4 | 610 + 780 = 1390 | lớn hơn, hi = 3 |
| 6 | 2 | 3 | 610 + 700 = 1310 | bằng, trả (2, 3) |

Kết quả: `((2, 3), 6)`, tức phòng 2 và 3, 6 bước.

## 6. Số bước nhiều nhất với 5.000 phòng

- Hai con trỏ: nhiều nhất n - 1 = **4.999 bước**.
- Vét cạn: nhiều nhất n(n - 1)/2 = 5.000 × 4.999 / 2 = **12.497.500 cặp**.

## 7. Độ phức tạp, điều kiện đã xếp

- Thời gian **O(n)**, bộ nhớ phụ **O(1)**.
- Nếu list **chưa xếp**, hàm **không còn đúng**, vì việc loại một phần tử dựa trên thứ tự tăng dần.
- Ví dụ ba phòng: `[700, 450, 610]`, ngân sách 1060. Cặp đúng là (1, 2): 450 + 610. Hàm tính 700 + 610 = 1310 (dịch `hi`), rồi 700 + 450 = 1150 (dịch `hi`), sau đó dừng và trả `(None, 2)`.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng: `[]`, 1400 | `(None, 0)` | `(None, 0)` |
| Một phòng: `[700]`, 1400 | `(None, 0)` | `(None, 0)` |
| Hai phòng cùng giá: `[700, 700]`, 1400 | `((0, 1), 1)` | `((0, 1), 1)` |
| Ngân sách bằng hai lần một giá: 7 phòng, 1040 = 2 × 520 | `(None, 6)` | `(None, 6)` |
| Ngân sách nhỏ hơn mọi tổng: 7 phòng, 800 | `(None, 6)` | `(None, 6)` |

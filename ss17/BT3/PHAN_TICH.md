# Phân tích lỗi: bảng shop cần hỗ trợ

## 1. Chạy tay mã hiện tại

Dữ liệu vào: `[78, 92, 85, 64, 97]`. Mã cũ không lưu `key`, nên mọi phép so sánh đều đọc lại `scores[i]`.

| Lượt i | scores[i] trước | scores[i] sau lần dịch đầu | Ô bị dịch | List sau lượt |
|---|---|---|---|---|
| 1 | 92 | 92 (không dịch) | không có | [78, 92, 85, 64, 97] |
| 2 | 85 | **92** (85 bị ghi đè) | ô 1 → ô 2 | [78, 92, 92, 64, 97] |
| 3 | 64 | **92** (64 bị ghi đè) | ô 2 → ô 3 | [78, 92, 92, 92, 97] |
| 4 | 97 | 97 (không dịch) | không có | [78, 92, 92, 92, 97] |

- **Lượt 2:** sau khi dịch, `j = 0` nên vòng lặp dừng vì `j > 0` sai. Dòng cuối ghi `scores[1] = scores[2]`, tức là 92.
- **Lượt 3:** sau một lần dịch, `j = 1`. Phép so sánh tiếp theo là `scores[1] > scores[3]`, tức `92 > 92`, sai nên vòng lặp dừng.

## 2. Lỗi làm mất giá trị cần chèn

Dòng gây mất giá trị là `scores[j + 1] = scores[j]` ở lần dịch đầu tiên. Lúc đó `j = i - 1`, nên `j + 1 = i`: phép gán ghi đè đúng ô đang giữ giá trị cần chèn.

Nguyên nhân gốc là giá trị này chưa được lưu ra biến trước khi dịch. Vì vậy `while ... > scores[i]` và `scores[j + 1] = scores[i]` đều đọc phải giá trị đã bị ghi đè.

Giá trị chỉ mất khi có ít nhất một lần dịch. Nếu không dịch, `j` vẫn bằng `i - 1`, và dòng cuối chỉ là `scores[i] = scores[i]`, không thay đổi gì.

**Cách sửa:** thêm `key = scores[i]`, rồi dùng `key` để so sánh và để đặt vào ô trống.

## 3. Lỗi không chèn được lên ô 0

Dòng gây lỗi là `while j > 0 and ...`. Khi `j = 0`, vòng lặp dừng trước khi so sánh `scores[0]`, nên giá trị đang chèn chỉ lên được tới ô 1.

**Chạy tay lượt chèn 55 với mã cũ nguyên vẹn** (`[61, 70, 84, 90, 55]`, `i = 4`):

| j | Kiểm tra | Việc làm | List |
|---|---|---|---|
| 3 | 3 > 0 và 90 > 55: đúng | dịch 90 sang ô 4 | [61, 70, 84, 90, 90] |
| 2 | 2 > 0 đúng, 84 > 90 sai | dừng, ghi `scores[3] = scores[4]` | [61, 70, 84, 90, 90] |

Với mã cũ, lỗi mất giá trị làm vòng lặp dừng trước khi tới ô 0. Để thấy riêng lỗi `j > 0`, ta giữ điều kiện này nhưng đã lưu `key = 55`:

| j | Kiểm tra | Việc làm | List |
|---|---|---|---|
| 3 | 90 > 55: đúng | dịch 90 | [61, 70, 84, 90, 90] |
| 2 | 84 > 55: đúng | dịch 84 | [61, 70, 84, 84, 90] |
| 1 | 70 > 55: đúng | dịch 70 | [61, 70, 70, 84, 90] |
| 0 | 0 > 0: sai | dừng, đặt 55 vào ô 1 | [61, **55**, 70, 84, 90] |

Số 61 không bao giờ được so sánh, nên 55 không lên được đầu bảng. Phải sửa thành `j >= 0`.

## 4. Lỗi ứng với bước nào

| Lỗi | Bước sai | Biểu hiện |
|---|---|---|
| Không lưu giá trị đang chèn | **B3** | B4 so sánh với giá trị sai, B5 đặt giá trị sai vào ô trống |
| Điều kiện `j > 0` | **B4** | Vòng dịch dừng trước ô 0, chưa "đi hết list" như đặc tả |

B5 đặt sai là hậu quả của hai lỗi trên. Vị trí `j + 1` trong câu lệnh B5 vẫn đúng.

## 5. Chèn 55 sau khi sửa

Vòng dịch chuyển **4 phần tử** (90, 84, 70, 61). Nó dừng vì lối ra **đã đi qua ô 0** (`j = -1`, nên `j >= 0` sai). Sau đó 55 được đặt vào ô 0: `[55, 61, 70, 84, 90]`.

## 6. Đảo thứ tự hai vế của điều kiện

Với `scores[j] > key and j >= 0`, khi `j = -1` Python đọc `scores[-1]` trước khi kiểm tra chỉ số. `scores[-1]` là phần tử cuối list, ở đây là 90.

- `90 > 55` đúng, rồi `j >= 0` sai, nên vòng lặp vẫn dừng.
- Kết quả vẫn là `[55, 61, 70, 84, 90]` và không có ngoại lệ.
- Tuy vậy, chương trình đã đọc một ô nằm ngoài phần đang xét và tốn thêm một phép so sánh.

Lỗi này khó phát hiện qua kết quả. Ở ngôn ngữ không cho phép chỉ số âm, nó có thể gây lỗi truy cập ngoài mảng. Vì vậy `j >= 0` phải đứng trước.

## 7. Số phép so sánh khi thêm một shop

Chỉ đếm phép so sánh điểm `scores[j] > key`. Bảng đã xếp có n shop (n ≥ 1), thêm một shop rồi gọi lại hàm:

| Trường hợp | n − 1 lượt đầu | Lượt chèn shop mới | Tổng |
|---|---|---|---|
| Ít nhất (điểm mới không nhỏ hơn điểm cuối bảng) | n − 1 | 1 | **n** |
| Nhiều nhất (điểm mới thấp hơn mọi shop) | n − 1 | n | **2n − 1** |

Ví dụ n = 4: thêm 95 tốn 4 phép so sánh, thêm 55 tốn 7 (đã đếm bằng chương trình). Khi n = 0, hàm không so sánh lần nào.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (list rỗng) | `[]` | `[]` |
| `[50]` (một phần tử) | `[50]` | `[50]` |
| `[80, 80, 75]` (điểm trùng) | `[75, 80, 80]` | `[75, 80, 80]` |
| `[61, 70, 84, 90, 55]` (nhỏ nhất ở cuối) | `[55, 61, 70, 84, 90]` | `[55, 61, 70, 84, 90]` |

Cả bốn lần gọi đều trả về `None`.

**Kiểm tra toàn bộ:** `python diem_uy_tin.py` in đúng hai dòng theo yêu cầu, và `pytest -q` báo `5 passed`.

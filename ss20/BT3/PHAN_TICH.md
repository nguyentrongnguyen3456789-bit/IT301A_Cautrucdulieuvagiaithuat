# Phân tích và thiết kế: CGV Showtimes CLI

## 1. Input / Output

Mỗi suất là `[mã, phim, giờ, phòng, ghế trống]`.

### 1.1. Trường hợp thường

| Chức năng | Input | Output |
|---|---|---|
| 1. Xem lịch theo tiêu chí | Tiêu chí 1, 2 hoặc 3 | List mới đã xếp, in từng dòng |
| 2. Đặt vé | Mã suất, số vé | `Đã đặt vé suất <mã>, còn <n> ghế`; ghế trống bị trừ |
| 3. Xem suất còn vé | Không | Các suất còn ghế, xếp theo tiêu chí 1 |
| 4. Thoát | Không | `Tạm biệt!` |

### 1.2. Dữ liệu sai

| Input sai | Output (sau `Lỗi:`) |
|---|---|
| Tiêu chí khác 1, 2, 3 | `Tiêu chí phải là 1, 2 hoặc 3` |
| Mã suất không tồn tại | `Không có suất <mã>` |
| Suất còn 0 ghế | `Suất <mã> đã hết vé` |
| Số vé không phải số nguyên từ 1 đến số ghế trống | `Số vé phải từ 1 đến <ghế trống>` |

Lựa chọn menu ngoài 1-4 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

### 1.3. Các bẫy

| Bẫy | Input | Output |
|---|---|---|
| 1. Cùng ghế trống | S03, S06, S01 cùng 42 ghế, tiêu chí 2 | S03 (09:15), S06 (19:30, P1), S01 (19:30, P3) |
| 2. Cùng giờ | S02, S03 cùng 09:15; S06, S01 cùng 19:30 | Phòng nhỏ đứng trước |
| 3. Không sửa lịch gốc | Xem theo tiêu chí bất kỳ | Lịch gốc giữ thứ tự lên lịch |
| 4. Hết vé | Đặt S04, hoặc đặt quá số ghế | Bị từ chối; suất 0 ghế không hiện ở chức năng 3 |
| 5. Cụm rạp lớn | 20.000 suất | Xếp trong 2 giây, mỗi lần một `sorted` |

## 2. Luồng chương trình

1. Tạo lịch bằng `make_shows()`.
2. Lặp: in menu, đọc lựa chọn.
3. Chọn 1: đọc tiêu chí, gọi `sort_shows`, in kết quả.
4. Chọn 2: đọc mã và số vé, gọi `book` (tìm suất → kiểm tra hết vé → kiểm tra số vé → trừ ghế).
5. Chọn 3: gọi `still_open`, in kết quả.
6. Gặp `ValueError`: in `Lỗi: <thông báo>` rồi quay lại bước 2.
7. Chọn 4: in lời chào và dừng.

## 3. Khóa tuple

| Tiêu chí | Khóa | Ý nghĩa |
|---|---|---|
| 1 | `(giờ, phòng)` | Giờ tăng, cùng giờ phòng tăng |
| 2 | `(-ghế, giờ, phòng)` | Ghế giảm, rồi giờ tăng, phòng tăng |
| 3 | `(phim, giờ)` | Tên phim tăng, cùng phim giờ tăng |

Python so sánh hai tuple từ trái sang phải. Phần tử đầu tiên khác nhau quyết định kết quả; các phần tử sau chỉ được xét khi các phần tử trước bằng nhau. Nếu hai khóa bằng nhau hoàn toàn, `sorted` giữ nguyên thứ tự ban đầu (sắp xếp ổn định).

Ở tiêu chí 2, đổi dấu số ghế biến "ghế giảm dần" thành "số âm tăng dần", còn giờ và phòng vẫn tăng dần.

Lưu ý: tên phim được so theo mã Unicode. Với dữ liệu mẫu thứ tự đúng A-Z, nhưng tên bắt đầu bằng chữ có dấu như "Đ" sẽ đứng sau "Z".

### Chạy tay tiêu chí 2

| Suất | Khóa |
|---|---|
| S01 | (-42, "19:30", 3) |
| S02 | (-120, "09:15", 1) |
| S03 | (-42, "09:15", 2) |
| S04 | (0, "21:50", 1) |
| S05 | (-80, "14:00", 2) |
| S06 | (-42, "19:30", 1) |

So khóa: -120 < -80 < -42 < 0. Ba suất cùng -42 được so tiếp bằng giờ: S03 (09:15) đứng đầu nhóm. S06 và S01 cùng 19:30 nên so phòng: 1 < 3.

**Kết quả:** S02, S05, S03, S06, S01, S04.

## 4. Vì sao dùng reverse=True là sai

Với khóa `(ghế, giờ, phòng)` và `reverse=True`, cả ba thành phần đều bị xếp giảm dần, không chỉ số ghế.

- Kết quả sai: S02, S05, **S01, S06, S03**, S04.
- Kết quả đúng: S02, S05, **S03, S06, S01**, S04.

Trong nhóm 42 ghế, suất 19:30 hiện trước suất 09:15, và phòng 3 hiện trước phòng 1.

## 5. Độ phức tạp, sorted và list.sort()

- `sort_shows`: thời gian O(n log n) trong trường hợp xấu nhất, bộ nhớ phụ O(n). Tạo n khóa tốn O(n).
- `sorted(x)` tạo một list mới và trả về list đó, `x` giữ nguyên.
- `x.sort()` xếp ngay trên `x`. Nó trả `None` theo quy ước của Python, để người dùng không nhầm rằng đã có một list mới.

List mới của `sorted` chỉ là bản sao nông: các suất bên trong vẫn là cùng đối tượng với lịch gốc. Hàm xếp không thay đổi chúng.

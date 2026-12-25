# Phân tích lỗi: tra mã vận đơn ở bưu cục

List dùng để chạy tay (8 mã, chỉ số 0 đến 7):
GH10021, GH10047, GH10052, GH10088, GH10113, GH10160, GH10194, GH10230.

## 1. Chạy tay mã hiện tại (tra GH10021)

Cột steps ghi giá trị trước và sau khi tăng trong vòng đó.

| Vòng | lo | hi | mid | codes[mid] | steps | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | GH10088 | 0 → 1 | GH10088 > GH10021 nên hi = 2 |
| 2 | 0 | 2 | 1 | GH10047 | 1 → 2 | GH10047 > GH10021 nên hi = 0 |

Lý do vòng lặp dừng: lúc này lo = 0, hi = 0 nên điều kiện `lo < hi` sai. Đoạn đang xét vẫn còn một phần tử là codes[0] = GH10021 nhưng không được xét. Hàm trả (None, 2).

## 2. Lỗi làm mã đầu, mã cuối bị báo không có

- **Dòng lỗi:** `while lo < hi:`
- **Trái với bước B2:** chỉ được dừng khi `lo > hi`. Khi `lo == hi` vẫn còn một phần tử cần xét, nên điều kiện đúng là `while lo <= hi:`.
- **Hậu quả:** khi đoạn thu hẹp còn đúng một phần tử, hàm bỏ qua phần tử đó. Với list này, GH10021 và GH10230 đều rơi vào trường hợp đó.
- **Vì sao GH10088 không bị ảnh hưởng:** mid đầu tiên là (0 + 7) // 2 = 3, đúng vị trí của GH10088. Mã được tìm thấy khi lo = 0, hi = 7, trước khi đoạn thu hẹp.

## 3. Lỗi làm thiếu số bước

- **Dòng lỗi:** `steps += 1` đặt sau `return mid, steps`.
- **Vì sao vòng tìm thấy không được đếm:** `return` thoát khỏi hàm ngay, nên lệnh tăng phía sau không chạy. Vì vậy GH10088 ghi 0 bước dù đã xét 1 lần.
- **Trái với bước B3:** phải tính mid, tăng steps, rồi mới so sánh và trả kết quả.
- **Ghi chú:** ở các lần tra không tìm thấy, lệnh tăng vẫn chạy đủ sau mỗi lần so sánh. Số bước của các dòng đó thiếu là do lỗi ở mục 2 làm mất một lần xét.

## 4. Chạy tay sau khi sửa (tra GH10230)

| Vòng | lo | hi | mid | codes[mid] | steps | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | GH10088 | 1 | GH10088 < GH10230 nên lo = 4 |
| 2 | 4 | 7 | 5 | GH10160 | 2 | GH10160 < GH10230 nên lo = 6 |
| 3 | 6 | 7 | 6 | GH10194 | 3 | GH10194 < GH10230 nên lo = 7 |
| 4 | 7 | 7 | 7 | GH10230 | 4 | Bằng nhau, trả (7, 4) |

Kết quả: `GH10230: vị trí 7, 4 bước`. Vòng 4 có lo == hi, là vòng mà mã cũ bỏ qua.

## 5. Số bước nhiều nhất với 1.000 mã

Nhiều nhất là **10 bước**. Mỗi lần xét không trúng, đoạn còn lại tối đa bằng một nửa (làm tròn xuống). Kích thước đoạn trong trường hợp xấu nhất: 1000, 500, 250, 125, 62, 31, 15, 7, 3, 1. Đó là 10 lần xét. Nói cách khác, 2^9 = 512 ≤ 1000 < 2^10 = 1024, nên số bước tối đa là floor(log2 1000) + 1 = 10.

Mã chỉ cần **1 bước** là mã ở chỉ số (0 + 999) // 2 = **499**, tức mã thứ 500 trong list.

## 6. List rỗng

Với list rỗng, lo = 0 và hi = -1. Vì `lo > hi` ngay từ đầu nên vòng lặp không chạy, hàm trả (None, 0) và `report` in `GH10021: không có, 0 bước`.

Hàm sau khi sửa **không truy cập codes[mid] nào**, nên không phát sinh IndexError.

## 7. Độ phức tạp

- **Thời gian:** O(log n) trong trường hợp xấu nhất; tốt nhất O(1) khi mã nằm đúng mid đầu tiên. Ở đây coi mỗi lần so sánh mã 7 ký tự là O(1).
- **Bộ nhớ phụ:** O(1), chỉ dùng lo, hi, mid, steps và không sao chép list.

## 8. Bộ dữ liệu thử

"List 8 mã" là list ở đầu tài liệu. Kết quả ghi dạng (vị trí, số bước).

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng, tra GH10021 | (None, 0) | (None, 0) |
| List một mã ["GH10021"], tra GH10021 (có) | (0, 1) | (0, 1) |
| List một mã ["GH10021"], tra GH10022 (không có) | (None, 1) | (None, 1) |
| Mã đầu: list 8 mã, tra GH10021 | (0, 3) | (0, 3) |
| Mã cuối: list 8 mã, tra GH10230 | (7, 4) | (7, 4) |
| Mã không có: list 8 mã, tra GH10100 | (None, 3) | (None, 3) |

`python tra_van_don.py` in đúng cả 5 dòng yêu cầu, và `pytest -q` báo 5 passed.
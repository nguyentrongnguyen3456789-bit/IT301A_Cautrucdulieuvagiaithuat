# Phân tích và thiết kế: số vé theo khoảng ngày Galaxy Cinema

## 1. Input / Output

Ký hiệu: `n` là số ngày đang có. Ngày tính từ 1, khoảng ngày gồm cả hai đầu.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số vé từng ngày | Không nhập | `Ngày <d>: <số> vé` cho từng ngày, cuối cùng `Có <n> ngày` | Ngày 0 vé vẫn in `0 vé` |
| 2. Tổng vé trong khoảng | `a`, `b` (chuỗi, đổi sang int) | `Ngày <a> đến <b>: <tổng> vé` | `Lỗi: Ngày phải là số nguyên từ 1 đến <n>` (chữ, 0, số âm, lớn hơn n); `Lỗi: Khoảng ngày không hợp lệ: <a> - <b>` (a > b). Khi a = b, tổng là số vé của ngày đó |
| 3. Trung bình trong khoảng | `a`, `b` (chuỗi, đổi sang int) | `Trung bình ngày <a> đến <b>: <x> vé/ngày` (1 chữ số thập phân) | Giống chức năng 2 |
| 4. Thêm ngày mới | Số vé (chuỗi, đổi sang int, từ 0 đến 100000) | `Đã thêm ngày <d>: <số> vé` | `Lỗi: Số vé phải là số nguyên từ 0 đến 100000`, không thêm gì |
| 5. Thoát | Không nhập | `Tổng <t> vé trong <n> ngày. Tạm biệt!` | Không có |
| Chọn menu | Chuỗi | Chạy chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```
sales  <- make_sales()
prefix <- build_prefix(sales)          (dựng một lần)
lặp:
    in menu, đọc lựa chọn
    nếu 1: in từng ngày, in số ngày
    nếu 2 hoặc 3:
        đọc a, kiểm tra 1..n; đọc b, kiểm tra 1..n
        nếu a > b: báo lỗi
        tổng <- prefix[b] - prefix[a-1]
        nếu 3: chia cho (b - a + 1), làm tròn 1 chữ số
        in kết quả
    nếu 4: đọc số vé, kiểm tra 0..100000
           thêm vào sales; thêm prefix[cuối] + số vé vào prefix
    nếu 5: in tổng prefix[cuối], số ngày; thoát
    khác: báo lựa chọn không hợp lệ
    nếu dữ liệu sai: in "Lỗi: <thông báo>", quay lại menu
```

## 3. Mảng cộng dồn của 14 ngày mẫu; công thức và chạy tay

`prefix[0] = 0`, `prefix[i] = prefix[i-1] + số vé ngày i`.

| Ngày | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Số vé | - | 120 | 95 | 80 | 150 | 210 | 340 | 310 |
| prefix | 0 | 120 | 215 | 295 | 445 | 655 | 995 | 1305 |

| Ngày | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|
| Số vé | 130 | 90 | 85 | 160 | 230 | 360 | 330 |
| prefix | 1435 | 1525 | 1610 | 1770 | 2000 | 2360 | 2690 |

**Công thức:** tổng từ ngày a đến ngày b = `prefix[b] - prefix[a-1]`.

`prefix[b]` là tổng các ngày 1..b. Ta chỉ cần bỏ các ngày đứng **trước** a, tức ngày 1..a-1, có tổng là `prefix[a-1]`. Nếu trừ `prefix[a]` thì ngày a cũng bị bỏ, kết quả thiếu ngày đầu (lỗi của bản cũ).

- Ngày 5 đến 7: `prefix[7] - prefix[4] = 1305 - 445 = 860` (= 210 + 340 + 310). Nếu trừ `prefix[5]` chỉ được 650, thiếu 210 vé.
- Ngày 7 đến 7: `prefix[7] - prefix[6] = 1305 - 995 = 310`. Nếu trừ `prefix[7]` sẽ được 0.

## 4. Thêm ngày mới; sửa ngày cũ

**Thêm ngày:** ngày mới nằm cuối nên không làm đổi tổng của các ngày trước. Chỉ cần một lần `append(prefix[-1] + số vé)`.

**Sửa ngày cũ d:** mọi ô `prefix[d]` đến `prefix[n]` đều chứa ngày d. Tính `chênh lệch = số mới - số cũ`, rồi cộng chênh lệch vào từng ô từ d đến n (và sửa `sales[d-1]`). Cần `n - d + 1` phép cộng, xấu nhất là O(n). Chương trình này chưa có chức năng sửa.

## 5. Số phép cộng và Big-O

Với n = 300.000 ngày, q = 200.000 câu hỏi, trường hợp xấu nhất là câu nào cũng hỏi cả 300.000 ngày.

| | Bản cũ | Bản mới |
|---|---|---|
| Chuẩn bị | Không | 300.000 phép cộng (một lần) |
| Trả lời 200.000 câu | 200.000 × 300.000 = 60.000.000.000 phép cộng | 200.000 phép trừ |
| Tổng cộng | 6 × 10^10 | 500.000 phép tính |

| Thao tác | Big-O |
|---|---|
| Dựng mảng cộng dồn | O(n), thêm O(n) bộ nhớ |
| Một câu hỏi | O(1) |
| Thêm một ngày | O(1) (trung bình, do `append`) |
| q câu hỏi, bản cũ | O(q × n) |
| q câu hỏi, bản mới | O(n + q) |

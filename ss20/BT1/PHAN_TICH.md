# Phân tích và thiết kế: Long Châu Delivery Merge CLI

## 1. Input / Output

Mỗi đơn là một cặp `(giờ giao, mã đơn)`. Kho A và kho B là hai list đã xếp theo giờ.

### 1.1. Trường hợp thường

| Chức năng | Input | Output |
|---|---|---|
| 1. Xem hai kho | Hai kho | Danh sách đơn của kho A, rồi kho B |
| 2. Thêm đơn | Kho (A/B), mã đơn, giờ giao | `Đã thêm <mã> vào kho <A/B>`; đơn nằm cuối kho |
| 3. Lịch giao chung | Hai kho | List mới theo giờ và `Tổng <n> đơn, <c> phép so sánh` |
| 4. k đơn sớm nhất | Hai kho, k | k dòng đầu của lịch chung |
| 5. Thoát | Không | `Đang có <n> đơn. Tạm biệt!` |

### 1.2. Dữ liệu sai

| Input sai | Output (sau `Lỗi:`) |
|---|---|
| Kho khác A, B | `Kho phải là A hoặc B` |
| Mã không đúng dạng LC + 4 chữ số | `Mã đơn phải có dạng LC và 4 chữ số` |
| Mã đã có ở một trong hai kho | `Mã đơn đã có: <mã>` |
| Giờ sai dạng hoặc ngoài 06:00-22:00 | `Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00` |
| Giờ sớm hơn đơn cuối của kho | `Giờ giao không được sớm hơn đơn cuối của kho (<giờ>)` |
| k không phải số nguyên từ 1 đến n | `Số đơn phải từ 1 đến <n>` |

Lựa chọn menu ngoài 1-5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

### 1.3. Các bẫy

| Bẫy | Input | Output |
|---|---|---|
| 1. Cùng giờ | LC1003 (A) và LC1004 (B) cùng 09:30 | LC1003 đứng trước LC1004 |
| 2. Một kho rỗng | `[]` và kho B | List mới bằng kho B, 0 phép so sánh |
| 3. Không sửa kho | Xem lịch chung | Hai kho giữ nguyên; kết quả là list khác |
| 4. Giữ kho đã xếp | Giờ sớm hơn đơn cuối, hoặc mã trùng ở kho kia | Từ chối, kho không đổi |
| 5. Ngày cao điểm | 100.000 đơn mỗi kho | Trộn xong trong 2 giây, không dùng `sort()`, `sorted()` |

## 2. Luồng chương trình

1. Tạo hai kho bằng `make_sources()`.
2. Lặp: in menu, đọc lựa chọn.
3. Lựa chọn 1-4: gọi hàm tương ứng và in kết quả.
4. Gặp `ValueError`: in `Lỗi: <thông báo>` rồi quay lại bước 2.
5. Lựa chọn 5: in tổng số đơn và dừng.

Khi thêm đơn: kiểm tra kho → nhập mã, giờ → kiểm tra dạng mã → mã trùng → dạng giờ → giờ so với đơn cuối → thêm vào cuối kho.

## 3. Giải thuật trộn

- **B1.** Tạo list rỗng `merged`, đặt `i = 0`, `j = 0`, `c = 0`.
- **B2.** Nếu `i = n` hoặc `j = m` thì sang B5.
- **B3.** Tăng `c`. Nếu `giờ A[i] <= giờ B[j]` thì thêm `A[i]`, tăng `i`; ngược lại thêm `B[j]`, tăng `j`.
- **B4.** Quay lại B2.
- **B5.** Nối `A[i:]` và `B[j:]` vào `merged` (không tính so sánh).
- **B6.** Trả `(merged, c)`.

### Lưu đồ

```mermaid
flowchart TD
    S([Bắt đầu]) --> I[merged rỗng; i = 0; j = 0; c = 0]
    I --> W{i < n và j < m?}
    W -- Đúng --> C[c = c + 1]
    C --> D{"giờ A[i] <= giờ B[j]?"}
    D -- Đúng --> A["thêm A[i]; i = i + 1"]
    D -- Sai --> B["thêm B[j]; j = j + 1"]
    A --> W
    B --> W
    W -- Sai --> T["nối A[i:] và B[j:]"]
    T --> E([Trả merged, c])
```

### Chạy tay trên dữ liệu mẫu

A = 08:00 LC1001, 09:30 LC1003, 11:15 LC1006

B = 07:45 LC1002, 09:30 LC1004, 10:00 LC1005, 13:20 LC1007

`i`, `j` là giá trị trước khi lấy đơn.

| Bước | i | j | So sánh | Đơn được lấy | c |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 08:00 <= 07:45: sai | LC1002 (B) | 1 |
| 2 | 0 | 1 | 08:00 <= 09:30: đúng | LC1001 (A) | 2 |
| 3 | 1 | 1 | 09:30 <= 09:30: đúng | LC1003 (A) | 3 |
| 4 | 2 | 1 | 11:15 <= 09:30: sai | LC1004 (B) | 4 |
| 5 | 2 | 2 | 11:15 <= 10:00: sai | LC1005 (B) | 5 |
| 6 | 2 | 3 | 11:15 <= 13:20: đúng | LC1006 (A) | 6 |
| Nối đuôi | 3 | 3 | không so sánh | LC1007 (B) | 6 |

## 4. Số phép so sánh và độ phức tạp

- **Ít nhất:** `min(n, m)`, khi mọi đơn của kho ngắn hơn được lấy hết trước. Nếu một kho rỗng thì bằng 0.
- **Nhiều nhất:** `n + m - 1` (khi n, m >= 1), khi hai kho đan xen đến phần tử cuối. Nếu một kho rỗng thì bằng 0.
- **Thời gian:** O(n + m), vì mỗi đơn được đưa vào kết quả đúng một lần.
- **Bộ nhớ phụ:** O(n + m) cho list kết quả (và lát cắt tạm khi nối đuôi); các biến `i`, `j`, `c` chỉ tốn O(1).

## 5. Vì sao dùng `<=`

Khi hai đơn đang xét cùng giờ, `giờ A[i] <= giờ B[j]` đúng nên đơn kho A được lấy trước. Đơn kho B vẫn ở vị trí `j`, chờ lượt sau. Nếu dùng `<`, điều kiện sẽ sai khi cùng giờ và đơn kho B bị lấy trước.

Nếu một kho có nhiều đơn cùng giờ, tất cả đơn giờ đó của kho A được lấy hết rồi mới đến kho B, và thứ tự trong từng kho được giữ nguyên.
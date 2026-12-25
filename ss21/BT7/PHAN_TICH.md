# Phân tích lỗi: tra mọi đơn của một khách

keys = ["KH01", "KH03", "KH03", "KH03", "KH05", "KH07", "KH07"] (chỉ số 0 đến 6, len = 7).

## 1. Chạy tay insert_position(keys, "KH03"), mã hiện tại

| Vòng | lo | hi | mid | keys[mid] | ket_qua | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | KH03 | 7 (không đổi) | Bằng target nên `return 3` ngay |

Kết quả là **3**, đúng phải là **1** (vị trí đầu tiên của KH03).

## 2. Lỗi làm thiếu đơn

- **Dòng lỗi:** `if keys[mid] == target: return mid`
- **Trái với B3:** khi `keys[mid] >= target` phải ghi `ket_qua = mid` rồi tìm tiếp bên trái (`hi = mid - 1`). Giải thuật không có nhánh dừng khi bằng nhau.
- **Hậu quả:** `orders_of` bắt đầu từ chỉ số 3 và chỉ đi sang phải, nên đơn ở chỉ số 1 và 2 bị bỏ sót.
- **Vì sao KH01 vẫn đúng:** KH01 chỉ có một đơn, nên vị trí nào tìm được cũng là vị trí đầu tiên. Các vòng: mid = 3 (KH03 > KH01), mid = 1 (KH03 > KH01), mid = 0 (bằng, trả 0).

## 3. Chạy tay orders_of(orders, "KH07"), mã hiện tại

insert_position: mid = 3 (KH03 < KH07, lo = 4), rồi mid = 5 (KH07, trả 5).

| Lần kiểm tra while | i | keys[i] | Kết quả |
|---|---|---|---|
| 1 | 5 | KH07 | Thêm GH10160 |
| 2 | 6 | KH07 | Thêm GH10194 |
| 3 | 7 | không tồn tại | **IndexError** vì chỉ số lớn nhất là 6 |

## 4. Lỗi IndexError và điều kiện while đúng

Khi khách không nằm ở cuối list, vòng while gặp một mã khách khác và dừng trước khi ra ngoài list. Khách có đơn ở cuối thì không còn mã nào chặn lại, nên i tăng đến len(keys).

Lưu ý: nói "chỉ xảy ra với khách có đơn ở cuối list" là chưa đủ. Mã cũ cũng gây IndexError khi khách lớn hơn mọi mã (ví dụ KH99, vị trí chèn bằng len(keys)) và khi list rỗng.

Điều kiện đúng:

    while i < len(keys) and keys[i] == customer:

Thứ tự quan trọng vì `and` đánh giá ngắn mạch: nếu `i < len(keys)` sai thì vế sau không được tính, nên `keys[i]` không bị đọc. Đảo hai vế thì `keys[i]` được đọc trước và vẫn lỗi.

## 5. Chạy tay bản đã sửa: insert_position(keys, "KH03")

| Vòng | lo | hi | mid | keys[mid] | ket_qua | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | KH03 | 3 | >= target nên hi = 2 |
| 2 | 0 | 2 | 1 | KH03 | 1 | >= target nên hi = 0 |
| 3 | 0 | 0 | 0 | KH01 | 1 | < target nên lo = 1 |

lo = 1 > hi = 0 nên dừng, trả **1**.

## 6. Số bước của orders_of

- **Tìm vị trí đầu:** tối đa floor(log2 n) + 1 lần xét (với n ≥ 1).
- **Đi sang phải:** k lần đọc trúng, thêm tối đa 1 lần kiểm tra để dừng.
- **Tổng phần tìm và lấy đơn:** O(log n + k). Duyệt cả list cần n lần so sánh, tức O(n).
- **Tính cả hàm:** dòng `keys = [o[0] for o in orders]` duyệt n phần tử, nên toàn bộ `orders_of` vẫn là **O(n + log n + k) = O(n)** và tốn thêm O(n) bộ nhớ. Muốn đạt O(log n + k) thật sự thì phải dựng sẵn keys một lần rồi dùng lại, hoặc so sánh trực tiếp `orders[mid][0]`. Cả hai cách đều khác đặc tả hiện tại.

## 7. Đếm số đơn bằng hai lần tìm nhị phân

Tìm vị trí đầu của nhóm và vị trí ngay sau nhóm:

    so_don = insert_position(keys, customer + "\0") - insert_position(keys, customer)

`customer + "\0"` là chuỗi đứng ngay sau customer theo thứ tự so sánh, nên lần tìm thứ nhất trong công thức trả về chỉ số đầu tiên có keys[i] > customer. Ví dụ KH03: 4 - 1 = 3. Khách không có đơn cho kết quả 0. Với keys đã có sẵn, chi phí là O(log n), không phụ thuộc k.

## 8. Bộ dữ liệu thử

"List 7 đơn" là list trong đoạn chạy thử.

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng, tra KH01 | [] | [] |
| Khách nhỏ hơn mọi mã: list 7 đơn, tra KH00 | [] | [] |
| Khách lớn hơn mọi mã: list 7 đơn, tra KH99 | [] | [] |
| Nhiều đơn ở giữa: tra KH03 | ['GH10047', 'GH10052', 'GH10088'] | ['GH10047', 'GH10052', 'GH10088'] |
| Nhiều đơn ở cuối: tra KH07 | ['GH10160', 'GH10194'] | ['GH10160', 'GH10194'] |

`python don_cua_khach.py` in đúng cả 4 dòng yêu cầu, và `pytest -q` báo 4 passed.
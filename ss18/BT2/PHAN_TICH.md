# PHÂN TÍCH – QUẢN LÝ LÔ THUỐC THEO HẠN DÙNG

## 1. Input/Output từng chức năng

### Chức năng 1 – Xem lô theo hạn dùng
- **Input:** Danh sách lô trong kho, mỗi lô gồm mã lô, tên thuốc và hạn dùng.
- **Output:** Danh sách được xếp theo hạn dùng tăng dần; nếu cùng hạn dùng thì mã lô tăng dần.
- **Trường hợp thường:** Với dữ liệu mẫu, thứ tự hiển thị là L04, L02, L03, L01.
- **Bẫy cùng hạn:** Hai lô có cùng hạn được so sánh tiếp theo mã; mã nhỏ hơn đứng trước.
- **Bẫy kho lớn:** Dùng Insertion Sort. Danh sách gần xếp xong chỉ cần dịch chuyển ít phần tử, tránh dùng `sort()` hoặc `sorted()`.
- **Lưu ý:** Hàm trả danh sách mới, không thay đổi danh sách kho ban đầu.

### Chức năng 2 – Nhập lô mới
- **Input:** Mã lô, tên thuốc, hạn dùng.
- **Output:** Thêm lô vào cuối danh sách và thông báo `Đã nhập lô <mã>`.
- **Trường hợp thường:** Mã được bỏ khoảng trắng và chuyển thành chữ hoa; tên thuốc được bỏ khoảng trắng ở hai đầu.
- **Bẫy mã trống:** Báo `Lỗi: Mã lô không được để trống`.
- **Bẫy mã trùng, kể cả nhập chữ thường:** Báo `Lỗi: Mã lô đã có: <mã>`; kho không thay đổi.
- **Bẫy tên thuốc trống:** Báo `Lỗi: Tên thuốc không được để trống`.
- **Bẫy ngày sai:** Báo `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`; kho không thay đổi. Ngày phải đúng định dạng, năm 2020–2040 và là ngày hợp lệ trên lịch.

### Chức năng 3 – Xuất lô hết hạn trước
- **Input:** Danh sách lô trong kho.
- **Output:** Lấy và trả về lô có hạn dùng sớm nhất; nếu cùng hạn thì lấy mã nhỏ hơn. Lô được xóa khỏi kho.
- **Trường hợp thường:** Lô L04 được xuất trước vì có hạn 2026-08-05.
- **Bẫy cùng hạn:** Lô có mã nhỏ hơn được xuất trước.
- **Bẫy kho trống:** Báo lỗi `Kho trống`; không làm chương trình dừng.

### Chức năng 4 – Lô đã hết hạn tính đến ngày
- **Input:** Ngày kiểm tra dạng `YYYY-MM-DD`.
- **Output:** Các lô có hạn dùng **nhỏ hơn** ngày kiểm tra, theo hạn dùng tăng dần.
- **Trường hợp thường:** Nếu kiểm tra đến 2026-12-01, các lô có hạn trước ngày này được liệt kê.
- **Bẫy ngày đúng bằng hạn dùng:** Không tính là hết hạn; điều kiện là `hạn dùng < ngày kiểm tra`, không phải `<=`.
- **Bẫy ngày sai:** Báo `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`.
- **Bẫy không có lô hết hạn:** In `Không có lô hết hạn`.

### Chức năng 5 – Thoát
- **Input:** Người dùng chọn `5`.
- **Output:** In số lô còn trong kho và lời chào tạm biệt, sau đó kết thúc vòng lặp.
- **Bẫy nhập lựa chọn ngoài 1–5 hoặc ký tự:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu.

## 2. Vì sao YYYY-MM-DD so sánh chuỗi đúng thứ tự ngày?

Khi các thành phần năm, tháng, ngày đều có độ dài cố định và được viết từ lớn đến nhỏ (`YYYY-MM-DD`), thứ tự từ điển của chuỗi cũng là thứ tự thời gian: so sánh năm trước, nếu bằng nhau thì so sánh tháng, cuối cùng so sánh ngày.

Ví dụ: `2026-08-05` < `2026-11-30`, nên ngày 05/08/2026 sớm hơn ngày 30/11/2026.

Với `DD/MM/YYYY`, thành phần ngày đứng trước nên so sánh chuỗi không phản ánh thứ tự thời gian. Ví dụ `31/01/2026` > `01/12/2025` theo chuỗi vì ký tự đầu `3` lớn hơn `0`, nhưng ngày 31/01/2026 thực tế muộn hơn ngày 01/12/2025. Vì vậy dữ liệu phải được chuẩn hóa theo `YYYY-MM-DD` trước khi so sánh.

## 3. Giải thuật Insertion Sort

### Ý tưởng và các bước

1. Sao chép danh sách đầu vào để không làm thay đổi kho gốc.
2. Xem phần tử đầu tiên là đoạn đã có thứ tự.
3. Lần lượt lấy phần tử tại vị trí `i` làm `current`.
4. So sánh khóa `(hạn dùng, mã lô)` của `current` với các phần tử phía trước.
5. Khi phần tử phía trước có khóa lớn hơn, dịch phần tử đó sang phải.
6. Chèn `current` vào vị trí trống vừa tìm được.
7. Lặp đến hết danh sách và trả về bản sao đã xếp.

### Mã giả

```text
result = sao_chép(lots)
for i từ 1 đến độ_dài(result) - 1:
    current = result[i]
    j = i - 1
    while j >= 0 và khóa(result[j]) > khóa(current):
        result[j + 1] = result[j]
        j = j - 1
    result[j + 1] = current
return result

khóa(lô) = (lô.hạn_dùng, lô.mã_lô)
```

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách lots]
    B --> C[Đặt i = 1]
    C --> D{i < số phần tử?}
    D -- Không --> K[Trả về result]
    K --> L([Kết thúc])
    D -- Có --> E[Lưu current = result[i], j = i - 1]
    E --> F{j >= 0 và khóa result[j] > khóa current?}
    F -- Có --> G[Dịch result[j] sang result[j+1]]
    G --> H[Giảm j đi 1]
    H --> F
    F -- Không --> I[Chèn current tại result[j+1]]
    I --> J[Tăng i lên 1]
    J --> D
```

## 4. Số phép so sánh của Insertion Sort

Gọi `n` là số lô. Phép so sánh khóa giữa hai lô trong điều kiện vòng lặp được tính là một phép so sánh chính; kiểm tra biên `j >= 0` không tính vào số so sánh khóa.

- **Danh sách đã xếp:** Mỗi phần tử từ vị trí 1 chỉ cần so sánh một lần với phần tử ngay trước rồi dừng. Số so sánh khóa là `n - 1` (với 3.000 lô là 2.999).
- **Danh sách gần xếp xong (Bẫy 5):** 3.000 lô đầu đã theo hạn, lô cuối được thêm vào có hạn `2026-01-01`, nên nó phải dịch về đầu. 2.999 phần tử đầu cần một phép so sánh mỗi lượt; phần tử cuối cần so sánh với cả 3.000 phần tử phía trước. Tổng là `2.999 + 3.000 = 5.999` phép so sánh khóa. Số lần dịch chuyển là 3.000. Đây là lượng công việc tuyến tính, đáp ứng kiểm tra 1 giây.
- **Danh sách xếp ngược:** Mỗi phần tử mới phải so sánh với toàn bộ phần tử đứng trước. Số so sánh khóa là `1 + 2 + ... + (n - 1) = n(n - 1)/2`. Với 3.000 lô là `3.000 × 2.999 / 2 = 4.498.500`.

Độ phức tạp thời gian tốt nhất là `O(n)`, trường hợp gần xếp xong vẫn gần tuyến tính; trường hợp xấu nhất là `O(n²)`. Bộ nhớ phụ là `O(n)` do tạo bản sao để giữ nguyên danh sách đầu vào.

## 5. Luồng chương trình tổng quát

1. Tạo kho ban đầu bằng `make_lots()`.
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn 1, gọi `sort_by_expiry()` và in danh sách kết quả.
4. Nếu chọn 2, nhận mã, tên thuốc, hạn dùng; gọi `add_lot()`. Nếu có `ValueError`, in thông báo bắt đầu bằng `Lỗi:` và tiếp tục menu.
5. Nếu chọn 3, gọi `next_to_sell()`, in lô vừa xuất; nếu kho trống thì in lỗi và tiếp tục.
6. Nếu chọn 4, nhận ngày kiểm tra, gọi `expired()`; in các lô hết hạn hoặc `Không có lô hết hạn`. Nếu ngày sai thì in lỗi và tiếp tục.
7. Nếu chọn 5, in số lô còn lại và kết thúc.
8. Với lựa chọn khác, in thông báo lựa chọn không hợp lệ rồi quay lại bước 2.

Các hàm nghiệp vụ trong `han_dung.py` chỉ xử lý dữ liệu và trả kết quả hoặc phát sinh `ValueError`; việc nhập/xuất được thực hiện trong `main.py`.

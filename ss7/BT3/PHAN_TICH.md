# PHÂN TÍCH BÀI TẬP PHARMACITY ORDER CLEANUP CLI

## 1. Dữ liệu và các chức năng

Trong bài, mỗi đơn thuốc được lưu bằng một list gồm 3 phần: mã đơn, trạng thái và số tiền. Ví dụ:

```python
["PC1001", "MOI", 120000]
```

Em hiểu `MOI` là đơn đang chờ xử lý, còn `HUY` là đơn đã bị hủy.

| Chức năng | Input | Output / kết quả |
|---|---|---|
| Xem danh sách | Danh sách `orders` | In từng đơn và tổng số đơn; nếu rỗng thì báo chưa có đơn |
| Nhận đơn | Mã đơn, số tiền | Thêm đơn mới trạng thái `MOI`; sai dữ liệu thì báo lỗi |
| Hủy đơn | Mã đơn | Chuyển tất cả đơn cùng mã đang `MOI` thành `HUY`; trả về số đơn đã hủy |
| `compact()` | Danh sách đơn | Dồn đơn `MOI` lên đầu, trả về số đơn `MOI` và số lần gán |
| `drop_cancelled()` | Danh sách đơn | Bỏ các đơn `HUY`, trả về số đơn đã bỏ |
| `merge_duplicates()` | Danh sách đơn | Gộp các đơn trùng mã nằm cạnh nhau, giữ đơn đầu tiên |
| `reverse_in_place()` | Danh sách đơn | Đảo thứ tự danh sách ngay trên list ban đầu |

### Các trường hợp cần kiểm tra

- Nhận đơn: mã phải có dạng `PC` và 4 chữ số. Ví dụ `pc1007` được chuyển thành `PC1007`; `PC12` không hợp lệ.
- Số tiền phải là số nguyên dương. Nhập `0`, số âm hoặc chữ thì báo lỗi.
- Hủy đơn: nếu mã không có đơn `MOI`, chương trình báo `Không có đơn <MÃ> đang chờ`. Nếu có nhiều đơn cùng mã đang chờ thì hủy tất cả.
- Bỏ đơn hủy: chỉ giữ các đơn `MOI`, thứ tự của các đơn này không thay đổi.
- Gộp đơn: chỉ gộp các đơn cùng mã nằm liền nhau. Ví dụ `A, B, A` vẫn giữ nguyên cả 3 đơn.
- Danh sách rỗng vẫn có thể bỏ đơn, gộp đơn hoặc đảo thứ tự mà không bị lỗi. Danh sách có một đơn thì đảo xong vẫn như cũ.
- Menu chính chỉ nhận lựa chọn từ 1 đến 5. Menu phụ chỉ nhận lựa chọn từ 1 đến 3.
- Với danh sách lớn 200.000 đơn, không xóa từng phần tử bằng `remove()` trong vòng lặp vì sẽ phải dịch nhiều phần tử phía sau.

## 2. Chạy tay hàm `compact()` với 9 đơn mẫu

Quy ước: `R` là chỉ số đọc, `W` là vị trí ghi tiếp theo. Khi gặp đơn `MOI`, nếu `R` khác `W` thì đổi chỗ hai đơn. Mỗi lần đổi chỗ có 2 lần gán phần tử vào list. Nếu `R` bằng `W` thì không cần gán.

Danh sách ban đầu (chỉ ghi mã đơn và trạng thái cho dễ theo dõi):

```text
[1001-MOI, 1002-HUY, 1003-MOI, 1003-MOI, 1004-HUY,
 1005-MOI, 1005-MOI, 1005-MOI, 1006-MOI]
```

| Bước | R | W trước bước | Xử lý | List sau bước (theo mã đơn) | Số lần gán cộng thêm |
|---|---:|---:|---|---|---:|
| 1 | 0 | 0 | 1001 là MOI, đã đúng vị trí | 1001, 1002, 1003, 1003, 1004, 1005, 1005, 1005, 1006 | 0 |
| 2 | 1 | 1 | 1002 là HUY, bỏ qua | Không đổi | 0 |
| 3 | 2 | 1 | Đổi 1003 với 1002 | 1001, 1003, 1002, 1003, 1004, 1005, 1005, 1005, 1006 | 2 |
| 4 | 3 | 2 | Đổi 1003 với 1002 | 1001, 1003, 1003, 1002, 1004, 1005, 1005, 1005, 1006 | 2 |
| 5 | 4 | 3 | 1004 là HUY, bỏ qua | Không đổi | 0 |
| 6 | 5 | 3 | Đổi 1005 với 1002 | 1001, 1003, 1003, 1005, 1004, 1002, 1005, 1005, 1006 | 2 |
| 7 | 6 | 4 | Đổi 1005 với 1004 | 1001, 1003, 1003, 1005, 1005, 1002, 1004, 1005, 1006 | 2 |
| 8 | 7 | 5 | Đổi 1005 với 1002 | 1001, 1003, 1003, 1005, 1005, 1005, 1004, 1002, 1006 | 2 |
| 9 | 8 | 6 | Đổi 1006 với 1004 | 1001, 1003, 1003, 1005, 1005, 1005, 1006, 1002, 1004 | 2 |

Sau khi chạy hết list, có 7 đơn `MOI` ở đầu và 2 đơn `HUY` ở cuối. Thứ tự các đơn `MOI` vẫn giống thứ tự ban đầu. Có 6 lần đổi chỗ, mỗi lần 2 phép gán nên tổng cộng **12 lần gán phần tử vào list**. Hàm trả về `(7, 12)`.

## 3. So sánh cách dùng `remove()` và cách dồn tại chỗ

Nếu dùng `remove()` trong vòng lặp, mỗi lần xóa một đơn ở giữa list thì các phần tử phía sau phải dịch sang trái. Với 9 đơn mẫu, xóa đơn HUY ở vị trí thứ 2 làm 7 phần tử phía sau dịch; xóa đơn HUY còn lại làm 5 phần tử dịch. Tổng cộng có 12 lượt dịch phần tử.

Với 200.000 đơn, nếu có 100.000 đơn HUY xen kẽ, mỗi lần xóa lại phải dịch một đoạn list còn khá dài. Tổng số phần tử bị dịch có thể lên đến hàng tỷ, nên cách này rất chậm. Độ phức tạp trong trường hợp xấu là **O(n²)**.

Trong `drop_cancelled()`, em dùng hai chỉ số đọc và ghi. Chỉ số đọc đi qua list một lần; nếu gặp đơn `MOI` thì ghi nó vào vị trí tiếp theo. Sau khi duyệt xong, em tính số đơn bị bỏ rồi dùng `del orders[write_index:]` để cắt phần đuôi một lần. Cách này có độ phức tạp **O(n)**.

Việc dùng `del orders[write_index:]` ở cuối được chấp nhận vì đây là một lần cắt bỏ toàn bộ phần đuôi sau khi đã duyệt xong, không phải liên tục xóa từng phần tử trong vòng lặp. Nhờ vậy không lặp lại thao tác dịch list nhiều lần.

## 4. Cách gộp đơn trùng và đảo thứ tự

Với `merge_duplicates()`, em dùng một chỉ số đọc và một chỉ số ghi. Mỗi đơn được so sánh mã với đơn được giữ gần nhất. Nếu mã giống nhau thì bỏ qua; nếu khác thì ghi đơn đó vào vị trí tiếp theo. Vì chỉ so sánh với đơn đứng trước nên `A, B, A` không bị gộp nhầm. Cuối cùng cắt phần đuôi một lần.

Với `reverse_in_place()`, em đặt một chỉ số ở đầu list và một chỉ số ở cuối list. Mỗi lượt đổi chỗ hai phần tử rồi đưa hai chỉ số tiến vào giữa. Khi hai chỉ số gặp nhau hoặc đi qua nhau thì dừng. Cách này không cần tạo list mới.

## 5. Luồng hoạt động của chương trình

1. Chương trình gọi `make_orders()` để tạo danh sách 9 đơn mẫu.
2. In menu chính và nhận lựa chọn của người dùng.
3. Nếu chọn xem danh sách thì in các đơn theo thứ tự hiện tại.
4. Nếu chọn nhận đơn thì nhập mã và số tiền, kiểm tra dữ liệu rồi thêm đơn mới.
5. Nếu chọn hủy đơn thì nhập mã và chuyển các đơn đang `MOI` có mã đó thành `HUY`.
6. Nếu chọn dọn danh sách thì hiện menu phụ để bỏ đơn hủy, gộp đơn trùng hoặc đảo thứ tự.
7. Nếu nhập sai thì in thông báo lỗi và quay lại menu, không làm dừng chương trình.
8. Nếu chọn thoát thì in lời chào kết thúc.

## 6. Độ phức tạp

Gọi `n` là số đơn trong danh sách.

| Hàm | Big-O | Lý do |
|---|---|---|
| `add_order()` | O(1) trung bình | Thêm một đơn vào cuối list |
| `cancel_order()` | O(n) | Duyệt các đơn để tìm và hủy đơn cùng mã |
| `compact()` | O(n) | Duyệt list một lượt, đổi chỗ khi cần |
| `drop_cancelled()` | O(n) | Duyệt một lượt rồi cắt phần đuôi |
| `merge_duplicates()` | O(n) | Duyệt một lượt để so sánh các đơn liền nhau |
| `reverse_in_place()` | O(n) | Mỗi lượt xử lý hai phần tử, khoảng n/2 lượt |
| Xem danh sách | O(n) | In lần lượt tất cả đơn |

## 7. Kết quả kiểm tra

Em chạy lệnh:

```powershell
python kiem_tra.py
```

Kết quả nhận được:

```text
ĐẠT      | dồn đơn hủy về cuối, giữ thứ tự đơn còn hiệu lực
ĐẠT      | bỏ đơn hủy tại chỗ
ĐẠT      | gộp đơn trùng liền nhau
ĐẠT      | đảo ngược bằng hai chỉ số
ĐẠT      | nhận, hủy đơn và dữ liệu sai
ĐẠT      | 200.000 đơn
ĐẠT      | chạy thử main.py với các thao tác mẫu
Kết quả: 7/7 mục đạt
```

Sau khi kiểm tra, các chức năng đều đạt theo file kiểm tra được cung cấp.

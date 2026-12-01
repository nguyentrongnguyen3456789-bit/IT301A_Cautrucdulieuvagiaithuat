# PHÂN TÍCH BÀI TOÁN GHTK DAILY ORDERS CLI

## 1. Giới thiệu

Bài toán xây dựng chương trình quản lý đơn hàng giao trong ngày của bưu cục GHTK.

Mỗi đơn hàng được lưu bằng một list gồm 4 thông tin:
- Mã đơn.
- Người nhận.
- Quận.
- Tiền thu hộ.

Các đơn hàng được lưu trong một danh sách lớn.

## 2. Phân tích Input và Output

### Chức năng 1: Xem danh sách đơn và tổng tiền

- **Input:** Không có.
- **Xử lý:** Duyệt danh sách, in thông tin từng đơn và tính tổng tiền thu hộ.
- **Output:** Danh sách đơn, số lượng đơn và tổng tiền.

Trường hợp danh sách rỗng thì kết quả là 0 đơn và 0đ.

### Chức năng 2: Thêm đơn mới

- **Input:** Mã đơn, tên người nhận, quận và tiền thu hộ.
- **Xử lý:**
  + Xóa khoảng trắng đầu và cuối.
  + Chuyển mã đơn thành chữ in hoa.
  + Kiểm tra mã trống và mã bị trùng bằng cách duyệt danh sách.
  + Kiểm tra tên người nhận và quận.
  + Kiểm tra tiền thu hộ phải là số nguyên không âm.
  + Nếu hợp lệ thì thêm đơn vào cuối danh sách.
- **Output:** Thông báo thêm thành công hoặc thông báo lỗi.

Các trường hợp nhập sai:
- Mã trống: Mã đơn không được để trống.
- Mã trùng: Mã đơn <MÃ> đã tồn tại.
- Người nhận trống: Người nhận không được để trống.
- Quận trống: Quận không được để trống.
- Tiền âm, số thập phân hoặc nhập chữ: Tiền thu hộ phải là số nguyên không âm.

Nếu dữ liệu sai thì danh sách không thay đổi.

### Chức năng 3: Tra cứu đơn theo mã

- **Input:** Mã đơn cần tìm.
- **Xử lý:**
  + Chuẩn hóa mã thành chữ in hoa và xóa khoảng trắng đầu, cuối.
  + Duyệt danh sách từ đầu đến cuối.
  + Tăng biến đếm sau mỗi lần so sánh.
  + Nếu tìm thấy thì dừng tìm kiếm.
- **Output:** Thông tin đơn tìm thấy hoặc thông báo không tìm thấy, kèm số lần so sánh.

Trường hợp đặc biệt:
- Nhập gh1003 vẫn tìm được GH1003.
- Nếu không tìm thấy thì số lần so sánh bằng số đơn trong danh sách.
- Danh sách rỗng thì số lần so sánh bằng 0.

### Chức năng 4: Đếm đơn theo quận

- **Input:** Tên quận cần tìm.
- **Xử lý:** Duyệt danh sách và đếm những đơn có quận trùng với tên quận nhập vào. Không phân biệt chữ hoa và chữ thường, bỏ qua khoảng trắng ở đầu và cuối.
- **Output:** Tên quận và số lượng đơn.

Nếu quận không có đơn thì kết quả bằng 0.

### Chức năng 5: Thoát

- **Input:** Người dùng chọn số 5.
- **Xử lý:** In thông báo và sử dụng break để kết thúc vòng lặp.
- **Output:** Đã lưu ca làm việc. Tạm biệt!

## 3. Xử lý lựa chọn không hợp lệ

Các trường hợp nhập sai:
- Nhập chữ: abc.
- Nhập số lớn hơn 5: 7.
- Nhập số thập phân: 2.5.
- Bấm Enter không nhập gì.

Cách xử lý:
- Chuyển dữ liệu nhập vào thành số nguyên.
- Nếu dữ liệu không phải số nguyên hoặc nằm ngoài khoảng từ 1 đến 5 thì in thông báo lỗi.
- Sử dụng continue để quay lại menu và yêu cầu nhập lại.

## 4. Luồng hoạt động của chương trình

Bước 1: Khởi tạo danh sách đơn hàng bằng hàm make_orders().

Bước 2: Hiển thị menu.

Bước 3: Nhập lựa chọn của người dùng.

Bước 4: Kiểm tra lựa chọn:
- Chọn 1: Xem danh sách và tính tổng tiền.
- Chọn 2: Nhập thông tin và thêm đơn mới.
- Chọn 3: Tìm kiếm đơn theo mã.
- Chọn 4: Đếm đơn theo quận.
- Chọn 5: Thoát chương trình.
- Nếu nhập sai thì thông báo và yêu cầu nhập lại.

Bước 5: Nếu người dùng chưa chọn thoát, chương trình quay lại hiển thị menu.

## 5. Số lần so sánh của chức năng tra cứu

Chương trình sử dụng thuật toán tìm kiếm tuần tự.

Với 5 đơn hàng mẫu:

| Trường hợp | Mã đơn | Số lần so sánh |
|---|---|---:|
| Mã ở đầu danh sách | GH1001 | 1 |
| Mã ở cuối danh sách | GH1005 | 5 |
| Mã không tồn tại | GH9999 | 5 |

Với danh sách có n đơn:
- Tốt nhất: 1 lần so sánh (tìm thấy ngay phần tử đầu tiên).
- Xấu nhất: n lần so sánh (phải duyệt hết danh sách).
- Danh sách rỗng: 0 lần so sánh.

## 6. Độ phức tạp Big-O

Gọi n là số lượng đơn hàng.

| Chức năng | Big-O | Giải thích |
|---|---|---|
| Xem danh sách và tính tổng | O(n) | Duyệt toàn bộ danh sách |
| Thêm đơn mới | O(n) | Phải duyệt danh sách để kiểm tra mã trùng |
| Tra cứu đơn | O(n) | Tìm kiếm tuần tự |
| Đếm đơn theo quận | O(n) | Duyệt toàn bộ danh sách |

Nhận xét:

Các chức năng trên đều có độ phức tạp O(n) trong trường hợp xấu nhất vì cần duyệt danh sách đơn hàng.

Riêng chức năng tra cứu có thể tìm thấy ngay ở phần tử đầu tiên nên trường hợp tốt nhất là O(1).

## 7. Kết luận

Qua bài tập, em đã sử dụng list, vòng lặp, câu lệnh điều kiện và hàm trong Python để xây dựng chương trình quản lý đơn hàng.

Chương trình thực hiện được các chức năng xem đơn, thêm đơn, tìm kiếm, đếm đơn theo quận và xử lý dữ liệu nhập sai.

Thông qua bài tập, em hiểu thêm về cách sử dụng tìm kiếm tuần tự, cách đếm số lần so sánh và phân tích độ phức tạp thuật toán Big-O.
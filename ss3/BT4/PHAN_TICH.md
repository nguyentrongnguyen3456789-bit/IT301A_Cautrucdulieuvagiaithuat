# PHÂN TÍCH BÀI TOÁN TGDĐ SALES BOARD CLI

## 1. Giới thiệu bài toán

Bài toán yêu cầu xây dựng chương trình quản lý doanh số tháng của nhân viên bán hàng tại cửa hàng Thế Giới Di Động Quận 7.

Mỗi nhân viên gồm 3 thông tin: mã nhân viên, họ tên và doanh số tháng. Các thông tin này được lưu trong một danh sách.

Chương trình có các chức năng xem bảng doanh số, cập nhật doanh số, xóa nhân viên, tìm người có doanh số cao nhất và thấp nhất, thống kê KPI và tính doanh số trung bình.

## 2. Phân tích các chức năng

### Chức năng 1: Xem bảng doanh số

- Input: Người dùng chọn cách xem bảng.
- Xử lý:
  + Chọn 1 thì hiển thị theo thứ tự ban đầu.
  + Chọn 2 thì sắp xếp doanh số từ cao xuống thấp.
  + Nếu hai người có doanh số bằng nhau thì giữ thứ tự ban đầu.
- Output: Danh sách nhân viên.

Khi danh sách không có nhân viên thì thông báo chưa có nhân viên nào.

### Chức năng 2: Cập nhật nhân viên

**Cộng doanh số:**

- Input: Mã nhân viên và doanh số cần cộng.
- Xử lý: Tìm nhân viên theo mã, kiểm tra doanh số nhập vào rồi cộng vào doanh số hiện tại.
- Output: Thông báo cập nhật thành công hoặc báo lỗi.

Nếu không tìm thấy mã nhân viên thì báo không có nhân viên. Nếu doanh số nhập sai thì báo doanh số phải là số nguyên dương.

**Xóa nhân viên:**

- Input: Mã nhân viên cần xóa.
- Xử lý: Tìm nhân viên trong danh sách, nếu có thì xóa.
- Output: Thông báo đã xóa nhân viên hoặc báo lỗi nếu không tìm thấy.

### Chức năng 3: Tìm người cao nhất và thấp nhất

- Input: Không cần nhập.
- Xử lý: Duyệt danh sách để tìm người có doanh số cao nhất và thấp nhất.
- Output: In ra thông tin hai nhân viên.

Nếu có nhiều người bằng doanh số thì lấy người đứng trước trong danh sách. Nếu danh sách rỗng thì thông báo chưa có nhân viên nào.

### Chức năng 4: Thống kê

**Số nhân viên đạt KPI:**

- Input: Ngưỡng KPI do người dùng nhập.
- Xử lý: Đếm những nhân viên có doanh số lớn hơn hoặc bằng ngưỡng KPI.
- Output: Số nhân viên đạt KPI trên tổng số nhân viên.

Nếu nhập ngưỡng không phải số nguyên dương thì thông báo lỗi.

**Doanh số trung bình:**

- Input: Không cần nhập.
- Xử lý: Cộng doanh số của các nhân viên rồi chia cho tổng số nhân viên.
- Output: Doanh số trung bình, lấy một chữ số sau dấu phẩy.

Nếu danh sách rỗng thì không tính trung bình và thông báo chưa có nhân viên nào.

### Chức năng 5: Thoát

- Input: Người dùng chọn số 5.
- Xử lý: Kết thúc chương trình.
- Output: Đã chốt bảng doanh số. Tạm biệt!

## 3. Luồng hoạt động

1. Tạo danh sách nhân viên ban đầu.
2. Hiển thị menu chương trình.
3. Người dùng nhập chức năng muốn thực hiện.
4. Chương trình kiểm tra lựa chọn và thực hiện chức năng tương ứng.
5. Nếu nhập sai thì thông báo và quay lại menu.
6. Nếu chọn số 5 thì thoát chương trình.

## 4. Tìm hiểu sort() và sorted()

Trong Python có hai cách sắp xếp thường dùng là `sort()` và `sorted()`.

- `sort()` sắp xếp trực tiếp danh sách ban đầu, làm thay đổi thứ tự dữ liệu.
- `sorted()` tạo ra một danh sách mới đã được sắp xếp, không làm thay đổi danh sách ban đầu.

Trong bài này em sử dụng `sorted()` vì khi xem bảng xếp hạng, thứ tự nhân viên trong bảng gốc phải được giữ nguyên.

## 5. Cách tìm doanh số cao nhất và thấp nhất

Em sử dụng hai biến để lưu nhân viên có doanh số cao nhất và thấp nhất.

Ban đầu lấy nhân viên đầu tiên làm kết quả. Sau đó duyệt những nhân viên còn lại, nếu ai có doanh số cao hơn thì cập nhật người cao nhất, nếu thấp hơn thì cập nhật người thấp nhất.

Cách này chỉ cần duyệt danh sách một lần. Nếu doanh số bằng nhau thì không cập nhật nên người đứng trước được giữ lại.

- Thời gian: O(n) vì phải duyệt danh sách.
- Bộ nhớ phụ: O(1) vì chỉ sử dụng thêm hai biến để lưu kết quả.

Nếu sử dụng cách sắp xếp rồi lấy người đầu tiên và cuối cùng thì phải sắp xếp toàn bộ danh sách, mất nhiều thời gian hơn và không cần thiết trong bài này.

## 6. Độ phức tạp Big-O

Gọi n là số lượng nhân viên.

| Chức năng | Độ phức tạp |
|---|---|
| Tìm nhân viên | O(n) |
| Cộng doanh số | O(n) |
| Xóa nhân viên | O(n) |
| Xếp hạng doanh số | O(n log n) |
| Tìm cao nhất và thấp nhất | O(n) |
| Đếm nhân viên đạt KPI | O(n) |
| Tính doanh số trung bình | O(n) |

Nhìn chung, các chức năng đều phải duyệt qua danh sách nên phần lớn có độ phức tạp O(n). Riêng chức năng xếp hạng có độ phức tạp O(n log n) do phải sắp xếp dữ liệu.

## 7. Kết luận

Qua bài tập, em đã biết cách sử dụng list, vòng lặp, câu lệnh điều kiện và hàm để xây dựng chương trình quản lý doanh số nhân viên.

Ngoài ra, em hiểu thêm cách sắp xếp danh sách mà không làm thay đổi dữ liệu ban đầu, cách tìm doanh số cao nhất và thấp nhất bằng một lần duyệt và cách tính độ phức tạp Big-O.
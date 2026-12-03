
# PHÂN TÍCH – TECHCOMBANK SAVINGS CLI

## 1. Phân tích Input / Output

### Chức năng 1 – Nhập tiền gửi và lãi suất

- Input:
  - Tiền gửi: số nguyên từ 1.000.000 đến 10.000.000.000 đồng.
  - Lãi suất: từ 0 đến 20%/năm, tối đa 2 chữ số thập phân.
- Xử lý: Sử dụng parse_money() và parse_rate() để kiểm tra dữ liệu.
- Output: In thông báo đã lưu tiền gửi và lãi suất.
- Nếu nhập sai: In lỗi và quay lại menu.

### Chức năng 2 – Số dư sau n tháng

- Input: Số tháng từ 1 đến 600.
- Xử lý: Gọi balance_after() để tính lãi nhập gốc từng tháng.
- Output: In số dư sau n tháng.
- Nếu nhập sai: Báo lỗi số tháng.
- Nếu lãi suất bằng 0: Số dư không thay đổi.

### Chức năng 3 – Số tháng để đạt mục tiêu

- Input: Số tiền mục tiêu hợp lệ.
- Xử lý: Gọi months_to_reach() để tìm số tháng ít nhất.
- Output: Cần k tháng để đạt số tiền mục tiêu.
- Nếu mục tiêu nhỏ hơn hoặc bằng tiền gửi ban đầu: Trả về 0 tháng.
- Nếu tiền lãi bằng 0: Báo "Số dư không tăng, không bao giờ đạt mục tiêu".
- Nếu cần hơn 600 tháng: Báo "Cần hơn 600 tháng để đạt mục tiêu".

### Chức năng 4 – Bảng số dư cuối mỗi năm

- Input: Số năm từ 1 đến 50.
- Xử lý: Gọi yearly_table() để tính số dư sau mỗi 12 tháng.
- Output: In số dư cuối mỗi năm theo từng dòng.
- Nếu nhập sai: Báo lỗi số năm.

### Chức năng 5 – Thoát

- Input: Chọn 5.
- Output: In lời cảm ơn và kết thúc chương trình.

### Trường hợp menu sai hoặc chưa nhập dữ liệu

- Chọn ngoài 1–5: In thông báo lựa chọn không hợp lệ.
- Chọn chức năng 2, 3, 4 khi chưa nhập dữ liệu: In thông báo yêu cầu thực hiện chức năng 1 trước.

## 2. Luồng chương trình

1. Khởi tạo tiền gửi và lãi suất bằng None.
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn 1, nhập và kiểm tra tiền gửi, lãi suất.
4. Nếu chọn 2, 3 hoặc 4, kiểm tra dữ liệu đã nhập chưa.
5. Nhập thông tin cần thiết cho từng chức năng.
6. Gọi hàm nghiệp vụ tương ứng và in kết quả.
7. Nếu có ValueError, in thông báo lỗi và quay lại menu.
8. Nếu chọn 5, kết thúc chương trình.

## 3. Thiết kế các hàm đệ quy

### 3.1. Hàm balance_after()

- Trường hợp cơ sở: Khi months <= 0, trả về số dư hiện tại.
- Bước đệ quy:
  - Tính tiền lãi tháng hiện tại.
  - Cộng tiền lãi vào gốc.
  - Gọi lại hàm với số dư mới và months - 1.
- Điều kiện dừng: Mỗi lần gọi, số tháng giảm 1. Khi số tháng bằng 0, hàm kết thúc.
- Kể cả khi lãi suất bằng 0, số tháng vẫn giảm nên hàm vẫn dừng.

### 3.2. Hàm months_to_reach()

- Trường hợp cơ sở 1: Nếu số dư hiện tại >= mục tiêu thì trả về số tháng đã tính.
- Trường hợp cơ sở 2: Nếu tiền lãi một tháng bằng 0 thì báo lỗi vì số dư không thể tăng.
- Trường hợp cơ sở 3: Nếu đã tính đủ 600 tháng mà chưa đạt mục tiêu thì báo lỗi.
- Bước đệ quy:
  - Tính tiền lãi tháng hiện tại.
  - Cộng lãi vào gốc.
  - Tăng số tháng lên 1.
  - Gọi lại hàm với số dư mới.
- Điều kiện dừng: Hàm dừng khi đạt mục tiêu, tiền lãi bằng 0 hoặc đạt giới hạn 600 tháng.

Số tầng gọi tối đa:

Lần gọi đầu tiên có months = 0. Trong trường hợp cần kiểm tra đến giới hạn, các lần gọi có giá trị từ 0 đến 600.

Như vậy, tối đa có 601 tầng gọi tính cả lần gọi đầu tiên.

Giới hạn 600 tháng giúp tránh RecursionError vì số tầng gọi tối đa 601, thấp hơn giới hạn đệ quy mặc định thường dùng của Python khoảng 1.000 tầng.

Nếu chưa đạt mục tiêu sau 600 tháng, hàm chủ động báo lỗi thay vì tiếp tục đệ quy.

### 3.3. Hàm yearly_table()

- Trường hợp cơ sở: Khi years <= 0, trả về danh sách rỗng [].
- Bước đệ quy:
  - Tính số dư sau 12 tháng bằng balance_after().
  - Lưu số dư cuối năm hiện tại.
  - Gọi lại yearly_table() với số dư mới và years - 1.
  - Ghép kết quả năm hiện tại với kết quả các năm tiếp theo.
- Điều kiện dừng: Mỗi lần gọi, số năm giảm 1. Khi số năm bằng 0, hàm trả về danh sách rỗng.

## 4. Kết luận

Chương trình sử dụng đệ quy để giải quyết ba bài toán tính toán chính: số dư sau n tháng, số tháng đạt mục tiêu và bảng số dư cuối mỗi năm.

Các trường hợp đặc biệt như lãi suất bằng 0, tiền lãi bằng 0, mục tiêu đã đạt và thời gian vượt quá 600 tháng đều được xử lý.

Chương trình có menu, kiểm tra dữ liệu đầu vào và xử lý lỗi để không bị dừng khi người dùng nhập sai.

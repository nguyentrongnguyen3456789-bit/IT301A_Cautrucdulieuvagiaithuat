
# PHÂN TÍCH LỖI PHÂN TRANG

## 1. Lỗi tính tổng số trang

Với 7 đơn và 3 đơn mỗi trang:

7 // 3 = 2

Kết quả này sai vì còn dư 1 đơn nên cần thêm một trang.

Công thức tính số trang làm tròn lên:

(n_orders + size - 1) // size

Kiểm tra:
- 6 đơn: (6 + 3 - 1) // 3 = 2 trang.
- 7 đơn: (7 + 3 - 1) // 3 = 3 trang.
- 0 đơn: (0 + 3 - 1) // 3 = 0 trang.

## 2. Lỗi vị trí bắt đầu của trang

Trong code cũ:

start = page * size

Với trang 1 và size = 3:

start = 1 * 3 = 3

Trong khi đơn mới nhất nằm ở vị trí 6 trong danh sách newest_first.

Cần sửa cách tính để trang 1 bắt đầu từ đơn mới nhất:

i = len(orders) - 1 - (page - 1) * size

## 3. Lỗi trang 0

Trang 0 vẫn hiển thị đơn vì chương trình chưa kiểm tra số trang trước khi lấy dữ liệu.

Cần kiểm tra:
- page phải lớn hơn hoặc bằng 1.
- page không được vượt quá tổng số trang.

Nếu không hợp lệ thì trả về list rỗng.

## 4. Lỗi bộ nhớ

Lệnh orders[::-1] tạo một list mới chứa toàn bộ danh sách đã đảo ngược.

Với 50.000 đơn, chương trình tạo thêm 50.000 phần tử.

Bộ nhớ phụ của code cũ là O(n).

## 5. Cách lấy đơn trực tiếp từ danh sách

Đơn mới nhất của trang page nằm tại vị trí:

i = len(orders) - 1 - (page - 1) * size

Ví dụ trang 2, có 7 đơn và mỗi trang 3 đơn:

i = 7 - 1 - (2 - 1) * 3
i = 3

Lấy lần lượt:
- Vị trí 3: DH8004
- Vị trí 2: DH8003
- Vị trí 1: DH8002

Kết quả: ['DH8004', 'DH8003', 'DH8002']

Cách này không cần đảo ngược hoặc sao chép toàn bộ danh sách.

## 6. So sánh độ phức tạp

| Nội dung | Code cũ | Code mới |
|---|---|---|
| Thời gian | O(n) | O(size) |
| Bộ nhớ phụ | O(n) | O(size) |

Code mới chỉ duyệt và tạo list chứa các đơn thuộc trang cần lấy, không tạo bản sao toàn bộ danh sách.

## 7. Kết luận

Sau khi sửa, chương trình tính đúng tổng số trang, lấy đúng đơn mới nhất trước, xử lý trang không hợp lệ bằng list rỗng.

Ngoài ra, hàm get_page không làm thay đổi danh sách orders và chỉ sử dụng bộ nhớ phụ theo số đơn của một trang.

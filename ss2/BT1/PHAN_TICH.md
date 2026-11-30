
# PHÂN TÍCH LỖI HÀM FIND_ORDER

## 1. Lỗi điều kiện vòng lặp

Với danh sách có 4 đơn, điều kiện:

i < len(orders) - 1

tương đương với i < 3.

Do đó, biến i chỉ nhận các giá trị 0, 1, 2.

Đơn ở vị trí 3 (DH1004) không được kiểm tra. Đây là nguyên nhân khiến chương trình không tìm thấy đơn cuối cùng.

## 2. Lỗi vòng lặp vô hạn

Khi tìm DH0903 trong danh sách tuần trước:

| Lượt | i | checked | Đơn đang xét | Kết quả |
|---|---:|---:|---|---|
| 1 | 0 | 1 | DH0901 - Đã giao | Không khớp, i tăng lên 1 |
| 2 | 1 | 1 | DH0902 - Đã hủy | Gặp continue |

Từ lượt thứ 2 trở đi, i luôn bằng 1 và checked luôn bằng 1.

Nguyên nhân là lệnh continue làm chương trình quay lại đầu vòng lặp, bỏ qua lệnh i += 1. Vì vậy điều kiện vòng lặp luôn đúng và chương trình không thể dừng.

## 3. Cách sửa vòng lặp

Cần bỏ lệnh continue và sử dụng điều kiện if để kiểm tra đơn chưa bị hủy.

Sau mỗi lượt lặp, biến i phải được tăng lên 1 để chương trình chuyển sang đơn tiếp theo.

## 4. Kiểm tra số đơn đã xét

Trong mã nguồn cũ, đơn đã hủy không được cộng vào checked vì lệnh continue được thực hiện trước checked += 1.

Điều này không đúng yêu cầu đề bài.

Cần đặt checked += 1 trước khi kiểm tra trạng thái đơn hàng để tính tất cả các đơn đã đọc.

## 5. Xử lý đơn đã hủy

Khi tra DH0902, kết quả phải là:

(None, 3)

Vì đơn DH0902 có trạng thái Đã hủy nên được coi như không tồn tại. Không được trả về vị trí 1.

Chương trình vẫn phải kiểm tra hết 3 đơn để xác định không có đơn hợp lệ mang mã cần tìm.

## 6. Số đơn đã xét

Giả sử khách hàng có n đơn:

- Trường hợp tốt nhất: 1 đơn, khi mã cần tìm nằm ở vị trí đầu tiên và đơn đó không bị hủy.
- Trường hợp xấu nhất: n đơn, khi mã không tồn tại, nằm ở cuối danh sách hoặc chỉ xuất hiện ở đơn đã hủy.

Độ phức tạp:
- Tốt nhất: O(1).
- Xấu nhất: O(n).

## 7. Các trường hợp kiểm thử

### Trường hợp 1: Mã đơn có trong danh sách

Dữ liệu:
[
    {"code": "DH1001", "status": "Đang giao"},
    {"code": "DH1002", "status": "Đã giao"}
]

Mã cần tìm: DH1002

Kết quả mong đợi: (1, 2)

### Trường hợp 2: Mã đơn không có trong danh sách

Dữ liệu:
[
    {"code": "DH1001", "status": "Đang giao"},
    {"code": "DH1002", "status": "Đã giao"}
]

Mã cần tìm: DH9999

Kết quả mong đợi: (None, 2)

### Trường hợp 3: Danh sách rỗng

Dữ liệu: []

Mã cần tìm: DH1001

Kết quả mong đợi: (None, 0)

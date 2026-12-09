
# PHÂN TÍCH – CellphoneS Pre-order CLI

## 1. Mục tiêu

Quản lý danh sách khách đặt cọc điện thoại bằng danh sách liên kết đơn.

- head: Node khách ở vị trí đầu tiên.
- tail: Node khách ở vị trí cuối cùng.
- Vị trí người dùng nhập bắt đầu từ 1.
- Chỉ số trong code bắt đầu từ 0.
- Mỗi trang hiển thị tối đa 3 khách.
- Không dùng list Python để lưu danh sách trong PreorderList.

## 2. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem toàn bộ | Chọn 1 ở menu phụ | Danh sách và tổng số khách |
| Xem một trang | Chọn 2, nhập vị trí | Tối đa 3 khách |
| Khách đặt cọc | Mã khách | Thêm vào cuối danh sách |
| Chèn khách ưu tiên | Mã khách, vị trí | Chèn vào vị trí được chọn |
| Hủy suất | Vị trí | Xóa khách tại vị trí |
| Thoát | Chọn 5 | Kết thúc chương trình |

### Các trường hợp lỗi

- Mã sai dạng: Mã khách phải có dạng KH và 3 chữ số.
- Mã đã tồn tại: Khách <mã> đã có trong danh sách.
- Vị trí không phải số nguyên: Vị trí phải là số nguyên.
- Vị trí ngoài khoảng: Vị trí phải từ 1 đến <giới hạn>.
- Hủy khi danh sách rỗng: Danh sách đặt cọc đang trống.
- Menu phụ sai: Lựa chọn không hợp lệ.

## 3. Luồng xử lý

1. Tạo danh sách mẫu KH101 đến KH105.
2. Hiển thị menu chính.
3. Nhập lựa chọn.
4. Nếu chọn 1, hiển thị menu phụ để xem toàn bộ hoặc một trang.
5. Nếu chọn 2, kiểm tra mã rồi thêm khách vào cuối.
6. Nếu chọn 3, kiểm tra mã trước, kiểm tra vị trí sau rồi chèn khách.
7. Nếu chọn 4, kiểm tra danh sách và vị trí rồi xóa khách.
8. Nếu chọn 5, in lời chào và kết thúc.
9. Nếu nhập sai, thông báo lỗi và tiếp tục chương trình.

## 4. Sơ đồ con trỏ

Ký hiệu H là head, T là tail.

### 4.1. Chèn vào vị trí 1

Trước:

H
|
v
A -> B -> C -> None
              ^
              T

Sau khi chèn X:

H
|
v
X -> A -> B -> C -> None
                   ^
                   T

- X.next trỏ đến node A.
- head thay đổi từ A sang X.
- tail không thay đổi.
- Nếu danh sách rỗng, X vừa là head vừa là tail.

### 4.2. Chèn ở giữa

Trước:

H
|
v
A -> B -> C -> None
              ^
              T

Sau khi chèn X vào vị trí 2:

H
|
v
A -> X -> B -> C -> None
                   ^
                   T

- Tìm node đứng trước vị trí cần chèn.
- X.next trỏ đến B.
- A.next thay đổi từ B sang X.
- head và tail không thay đổi.

### 4.3. Chèn vào vị trí n + 1

Trước:

H
|
v
A -> B -> C -> None
              ^
              T

Sau:

H
|
v
A -> B -> C -> X -> None
                   ^
                   T

- X.next bằng None.
- C.next thay đổi từ None sang X.
- tail thay đổi từ C sang X.

### 4.4. Hủy vị trí n

Trước:

H
|
v
A -> B -> C -> D -> None
                   ^
                   T

Sau khi hủy D:

H
|
v
A -> B -> C -> None
              ^
              T

- Tìm node đứng trước node cần hủy là C.
- C.next thay đổi từ D sang None.
- tail thay đổi từ D về C.
- Nếu xóa node duy nhất, head và tail đều bằng None.

## 5. Số node phải đi qua và Big-O

Gọi n là số node trong danh sách, k là vị trí tính từ 1.

| Thao tác | Số node cần đi qua | Big-O |
|---|---|---|
| get(index) | Tối đa index + 1 node | O(n) |
| insert_at(k-1) | Tối đa k-1 node | O(n) |
| remove_at(k-1) | Tối đa k node | O(n) |
| page(start) | start-1 node và tối đa 3 node | O(n) |

### So sánh chèn ở đầu

Danh sách liên kết đơn:
- Tạo node mới.
- Cho node mới trỏ đến head cũ.
- Cập nhật head.
- Không phải di chuyển các node.
- Độ phức tạp O(1).

List Python:
- Dùng insert(0, value).
- Các phần tử hiện tại phải dịch chuyển sang phải.
- Độ phức tạp O(n).

## 6. Các trường hợp biên

| Trường hợp | Cách xử lý |
|---|---|
| Thêm vào danh sách rỗng | head và tail cùng trỏ node mới |
| Chèn vị trí 1 | Cập nhật head |
| Chèn vị trí n+1 | Cập nhật tail |
| Chèn giữa | Nối node mới vào giữa |
| Hủy vị trí 1 | Cập nhật head |
| Hủy vị trí n | Cập nhật tail về node trước |
| Hủy node duy nhất | head và tail bằng None |
| Trang cuối | Chỉ in các node còn lại |
| Mã đã tồn tại | Báo lỗi trước khi kiểm tra vị trí |
| Vị trí sai | Báo lỗi theo giới hạn hiện tại |
| Menu sai | Thông báo và tiếp tục vòng lặp |

## 7. Phân chia file

- dat_coc.py: Node, PreorderList và các hàm nghiệp vụ.
- main.py: Menu, nhập dữ liệu và hiển thị kết quả.
- kiem_tra.py: File kiểm tra được cung cấp, không chỉnh sửa.
- PHAN_TICH.md: Phân tích và thiết kế.


# PHÂN TÍCH – FPT Play Continue Watching CLI

## 1. Mục tiêu

Xây dựng danh sách Xem tiếp bằng danh sách liên kết đơn.

- Chương trình vừa mở nằm ở đầu (head).
- Chương trình lâu nhất chưa mở lại nằm ở cuối (tail).
- Danh sách tối đa 5 chương trình.
- Không dùng list Python để lưu danh sách.

## 2. Cấu trúc dữ liệu

- Node: Lưu tên chương trình và liên kết đến node tiếp theo.
- head: Trỏ đến node đầu tiên.
- tail: Trỏ đến node cuối cùng.
- Danh sách rỗng: head = None và tail = None.
- Danh sách có một node: head và tail cùng trỏ đến node đó.

## 3. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem danh sách | Không | Danh sách và số lượng |
| Mở chương trình | Tên chương trình | Đưa chương trình lên đầu |
| Xem tiếp | Không | Tên chương trình ở đầu |
| Đánh dấu xem xong | Tên chương trình | Xóa chương trình |
| Thoát | Lựa chọn 5 | Kết thúc chương trình |

### Trường hợp đặc biệt

- Tên trống hoặc dài hơn 40 ký tự: báo lỗi.
- Chương trình không tồn tại: báo lỗi.
- Mở lại chương trình ở đầu: không tạo bản trùng.
- Mở chương trình thứ sáu: xóa chương trình ở cuối.
- Danh sách rỗng: head và tail đều bằng None.

## 4. Luồng xử lý

### Mở chương trình

1. Kiểm tra tên chương trình.
2. Duyệt danh sách tìm chương trình.
3. Nếu đã tồn tại, đưa node đó lên đầu.
4. Nếu chưa tồn tại, thêm node mới vào đầu.
5. Nếu danh sách vượt quá 5 node, xóa node cuối.

### Đánh dấu đã xem xong

1. Nhập tên chương trình.
2. Tìm node cần xóa.
3. Nếu tìm thấy, cập nhật liên kết.
4. Nếu xóa tail, cập nhật tail về node trước.
5. Nếu danh sách rỗng, đưa head và tail về None.
6. Nếu không tìm thấy, thông báo lỗi.

### Mã giả

Tạo danh sách mẫu.

Lặp chương trình:
    Hiển thị menu.
    Nhập lựa chọn.

    Nếu chọn 1:
        In danh sách và số lượng.

    Nếu chọn 2:
        Nhập tên chương trình.
        Kiểm tra tên.
        Đưa chương trình lên đầu.
        Nếu vượt 5 chương trình thì xóa tail.

    Nếu chọn 3:
        Lấy chương trình ở head.

    Nếu chọn 4:
        Nhập tên chương trình.
        Tìm và xóa chương trình.

    Nếu chọn 5:
        In lời chào và kết thúc.

    Nếu lựa chọn không hợp lệ:
        In thông báo lỗi.

## 5. Sơ đồ head và tail

### 5.1. Trước khi mở lại chương trình ở tail

head
 |
 v
A -> B -> C -> D -> None
              ^
             tail

### 5.2. Sau khi mở lại chương trình D

head
 |
 v
D -> A -> B -> C -> None
                   ^
                  tail

Giải thích:
- Tìm node D và node đứng trước là C.
- Cho C.next = None.
- Cập nhật tail = C.
- Đưa D lên đầu danh sách.

### 5.3. Khi mở chương trình thứ sáu

Trước khi thêm:

head
 |
 v
A -> B -> C -> D -> E -> None
                         ^
                        tail

Sau khi thêm F:

head
 |
 v
F -> A -> B -> C -> D -> E -> None
                              ^
                             tail

Sau khi xóa E:

head
 |
 v
F -> A -> B -> C -> D -> None
                         ^
                        tail

Kết quả còn 5 chương trình.

## 6. Bảng trường hợp biên

### 6.1. Phương thức add_first

| Trường hợp | Cách xử lý |
|---|---|
| Danh sách rỗng | Gán cả head và tail cho node mới |
| Một node | Node mới trỏ đến head cũ |
| Nhiều node | Node mới trỏ đến head cũ rồi cập nhật head |

### 6.2. Phương thức remove

| Trường hợp | Cách xử lý |
|---|---|
| Danh sách rỗng | Trả về False |
| Một node | Đưa head và tail về None |
| Xóa head | Cập nhật head sang node tiếp theo |
| Xóa tail | Cập nhật tail về node đứng trước |
| Xóa node giữa | Node trước trỏ qua node bị xóa |
| Không tìm thấy | Trả về False |

## 7. Độ phức tạp Big-O

Gọi n là số node trong danh sách.

| Phương thức | Độ phức tạp |
|---|---|
| add_first | O(1) |
| add_last | O(1) |
| count | O(n) |
| find | O(n) |
| remove | O(n) |
| watch | O(n) |
| next_show | O(1) |

Giải thích:

- add_first: Chỉ cần thay đổi một vài liên kết.
- add_last: Có tail nên thêm trực tiếp vào cuối.
- count: Phải duyệt toàn bộ danh sách.
- find: Phải tìm node có giá trị cần thiết.
- remove: Phải tìm node và node đứng trước.
- watch: Phải duyệt để tìm chương trình, có thể cần xóa node cuối.
- next_show: Chỉ lấy giá trị ở head.

Kết luận: watch có độ phức tạp O(n).

## 8. Phân chia file

- xem_tiep.py: Chứa Node, ContinueList và các hàm nghiệp vụ.
- main.py: Chứa menu, nhập dữ liệu và hiển thị kết quả.
- kiem_tra.py: Dùng để kiểm tra chương trình.
- PHAN_TICH.md: Trình bày phân tích và thiết kế.

# PHÂN TÍCH BÀI TẬP CGV SEAT MAP CLI

## 1. Cách em lưu sơ đồ ghế

Trong bài này, em sử dụng list 2 chiều để lưu sơ đồ ghế của phòng chiếu.

Mỗi hàng là một list, trong đó:
- Dấu `.` là ghế còn trống.
- Dấu `X` là ghế đã có người đặt.

Ví dụ phòng có 2 hàng, mỗi hàng 3 ghế:

```python
hall = [
    [".", ".", "."],
    [".", ".", "."]
]
```

Khi đặt ghế A2 thì vị trí đó sẽ đổi từ `.` thành `X`.

## 2. Lỗi em cần chú ý khi tạo list 2 chiều

Có một cách tạo list em không sử dụng:

```python
hall = [["."] * 3] * 2
```

Vì cách này làm cho hai hàng cùng tham chiếu đến một list. Khi thay đổi một ghế ở hàng đầu thì hàng còn lại cũng có thể bị thay đổi theo.

Em kiểm tra bằng:

```python
print(hall[0] is hall[1])
```

Kết quả là `True`.

Vì vậy, trong bài em sử dụng:

```python
hall = [["."] * 3 for _ in range(2)]
```

Lúc này mỗi hàng được tạo riêng, kiểm tra bằng câu lệnh trên sẽ ra `False`.

## 3. Phân tích các hàm trong bài

**Hàm `make_hall()`**

Hàm này dùng để tạo phòng chiếu theo số hàng và số ghế được nhập vào. Trước khi tạo, em kiểm tra số hàng phải từ 1 đến 26 và số ghế phải từ 1 đến 30. Nếu không đúng thì báo lỗi.

**Hàm `parse_seat()`**

Hàm này giúp chuyển tên ghế thành vị trí trong list.

Ví dụ nhập `C5`:
- Chữ C đổi thành chỉ số hàng 2.
- Số 5 đổi thành chỉ số cột 4.

Kết quả là `(2, 4)`. Em dùng kết quả này để truy cập đúng ghế trong phòng.

**Hàm `book()`**

Hàm này dùng để đặt ghế. Đầu tiên em kiểm tra tên ghế, sau đó kiểm tra ghế đó đã có người đặt chưa. Nếu còn trống thì đổi thành `X`, nếu đã có người thì báo lỗi.

**Hàm `cancel()`**

Hàm này dùng để hủy ghế đã đặt. Nếu ghế đang là `X` thì đổi lại thành `.`. Nếu ghế đang trống thì thông báo chưa được đặt.

**Hàm `free_count()`**

Hàm này dùng để đếm số ghế còn trống và tổng số ghế trong phòng. Em sử dụng vòng lặp để duyệt từng hàng và dùng `count(".")` để đếm ghế trống.

**Hàm `find_block()`**

Hàm này dùng để tìm các ghế trống liền nhau theo số người cần ngồi.

Ví dụ cần tìm 3 ghế, chương trình sẽ duyệt từng hàng. Nếu gặp ghế trống thì tăng biến `count` lên 1. Nếu gặp ghế đã đặt thì đưa `count` về 0. Khi tìm đủ 3 ghế liên tiếp thì trả về ghế đầu và ghế cuối.

Nếu duyệt hết phòng mà không tìm được thì trả về `None`.

## 4. Cách chương trình hoạt động

Khi chạy `main.py`, chương trình tạo phòng chiếu mẫu gồm 5 hàng và 10 ghế mỗi hàng. Một số ghế đã được đặt trước trong danh sách `BOOKED`.

Sau đó menu được hiển thị để người dùng chọn:

- Chọn 1: Xem sơ đồ ghế và số ghế còn trống.
- Chọn 2: Nhập tên ghế để đặt.
- Chọn 3: Nhập tên ghế để hủy.
- Chọn 4: Nhập số người để tìm ghế ngồi cùng nhau.
- Chọn 5: Thoát chương trình.

Nếu nhập sai thông tin hoặc chọn chức năng không hợp lệ thì chương trình sẽ thông báo lỗi và quay lại menu.

## 5. Độ phức tạp của các hàm

Trong phần này, em tính theo số hàng và số ghế của phòng chiếu.

| Hàm | Độ phức tạp | Lý do |
|---|---|---|
| `make_hall()` | O(R × C) | Phải tạo từng ghế trong phòng |
| `parse_seat()` | O(1) | Kiểm tra và đổi vị trí một ghế |
| `book()` | O(1) | Chỉ kiểm tra và thay đổi một ghế |
| `cancel()` | O(1) | Chỉ kiểm tra và thay đổi một ghế |
| `free_count()` | O(R × C) | Phải duyệt qua các ghế để đếm |
| `find_block()` | O(R × C) | Có thể phải duyệt hết phòng để tìm ghế |

Trong đó R là số hàng, C là số ghế mỗi hàng.

## 6. Kết quả sau khi chạy kiểm tra

Sau khi hoàn thành, em chạy file kiểm tra bằng lệnh:

```powershell
python kiem_tra.py
```

Kết quả:

```text
ĐẠT      | tạo phòng: mỗi hàng một list riêng
ĐẠT      | đọc tên ghế
ĐẠT      | đặt, hủy ghế và đếm ghế trống
ĐẠT      | tìm k ghế trống liền nhau
ĐẠT      | phòng 26 x 30
ĐẠT      | chạy thử main.py với các thao tác mẫu
Kết quả: 6/6 mục đạt
```

Qua bài này, em hiểu rõ hơn cách sử dụng list 2 chiều, cách duyệt list, kiểm tra dữ liệu nhập vào và xử lý khi người dùng nhập sai. Đặc biệt, em hiểu được vì sao khi tạo list 2 chiều cần chú ý đến việc các hàng có bị dùng chung một list hay không.
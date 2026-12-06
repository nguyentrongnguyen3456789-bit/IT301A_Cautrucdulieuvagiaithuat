# PHÂN TÍCH LỖI – MẢNG ĐỘNG GPS

## 1. Lỗi đếm số điểm GPS

Trong code cũ, hàm `append()` thêm điểm vào `_data` và tăng `_size`.

Tuy nhiên, hàm `__len__()` lại trả về `_capacity` thay vì `_size`.

### Theo dõi 6 lần append

Ban đầu:

- `_size = 0`
- `_capacity = 1`

| Lần append | _size | _capacity |
|---|---:|---:|
| Ban đầu | 0 | 1 |
| Lần 1 | 1 | 1 |
| Lần 2 | 2 | 3 |
| Lần 3 | 3 | 3 |
| Lần 4 | 4 | 5 |
| Lần 5 | 5 | 5 |
| Lần 6 | 6 | 7 |

Sau 6 lần thêm, `_size = 6` nhưng `_capacity = 7`.

Nguyên nhân `len(points)` ra 7 là do hàm `__len__()` đang trả về `_capacity`.

### Cách sửa

```python
def __len__(self):
    return self._size
```

## 2. Lỗi kiểm tra chỉ số

Code cũ:

```python
def _normalize_index(self, index):
    if index < 0:
        index += self._size
    if not 0 <= index < self._capacity:
        raise IndexError("Chỉ số ngoài phạm vi phần tử")
    return index
```

Sau khi có 6 điểm:

- `_size = 6`
- `_capacity = 7`

Các chỉ số được chấp nhận:

- Chỉ số dương: 0, 1, 2, 3, 4, 5, 6.
- Chỉ số âm: -1, -2, -3, -4, -5, -6.

Trong đó, chỉ số 6 bị sai vì nó trỏ vào ô dự phòng, chưa có điểm GPS.

### Cách sửa

Thay `_capacity` bằng `_size`:

```python
if not 0 <= index < self._size:
    raise IndexError("Chỉ số ngoài phạm vi phần tử")
```

Như vậy, chương trình chỉ cho phép đọc những phần tử đã được thêm vào.

## 3. Lỗi mở rộng bộ nhớ

Code cũ:

```python
if self._size == self._capacity:
    self._resize(self._capacity + 2)
```

Mỗi lần đầy, chương trình chỉ tăng thêm 2 ô. Vì vậy, phải chép dữ liệu rất nhiều lần.

Với 10.000 lần append, các dung lượng lần lượt là:

```text
1, 3, 5, 7, 9, ..., 9999, 10001
```

Số tham chiếu phải chép là:

```text
1 + 3 + 5 + ... + 9999
= 5000 x 5000
= 25.000.000
```

Độ phức tạp của một lần append trung bình là **O(n)**.

### Cách sửa

Mỗi lần đầy, tăng dung lượng lên gấp đôi:

```python
if self._size == self._capacity:
    self._resize(self._capacity * 2)
```

## 4. Kiểm tra khi mở rộng gấp đôi

Với 10 điểm GPS, dung lượng thay đổi như sau:

| Lần mở rộng | Dung lượng cũ | Dung lượng mới | Số ô phải chép |
|---|---:|---:|---:|
| 1 | 1 | 2 | 1 |
| 2 | 2 | 4 | 2 |
| 3 | 4 | 8 | 4 |
| 4 | 8 | 16 | 8 |

Tổng số tham chiếu đã chép:

```text
1 + 2 + 4 + 8 = 15
```

Với 10.000 điểm:

```text
1 + 2 + 4 + ... + 8192
= 16383
```

Vì vậy, số tham chiếu đã chép giảm từ 25.000.000 xuống còn 16.383.

Độ phức tạp trung bình của append là **O(1) khấu hao**.

## 5. Bộ nhớ dự phòng khi mở rộng gấp đôi

Khi dung lượng tăng gấp đôi, bộ nhớ có thể còn gần bằng số phần tử đang có.

Ví dụ:

- Có 8 phần tử thì dung lượng là 8 ô.
- Thêm phần tử thứ 9 thì dung lượng tăng lên 16 ô.
- Lúc này có 9 phần tử thật và 7 ô dự phòng.

Ưu điểm: Không phải mở rộng và chép dữ liệu liên tục.

Nhược điểm: Có thể tốn thêm bộ nhớ do còn nhiều ô chưa sử dụng.

Đây là sự đánh đổi giữa bộ nhớ dự phòng và tốc độ thêm phần tử.

## 6. Các trường hợp kiểm thử

### Trường hợp 1: Mảng rỗng

Đầu vào:

```python
points = DynamicArray()
print(len(points))
```

Kết quả:

```text
0
```

### Trường hợp 2: Đọc chỉ số bằng size

Đầu vào:

```python
points = DynamicArray()
points.append("GPS1")
print(points[1])
```

Kết quả:

```text
IndexError: Chỉ số ngoài phạm vi phần tử
```

### Trường hợp 3: Đọc chỉ số -size

Đầu vào:

```python
points = DynamicArray()
points.append("GPS1")
print(points[-1])
```

Kết quả:

```text
GPS1
```

Lưu ý: `-size` là chỉ số đầu tiên của list, nên khi có 1 phần tử thì `-1` vẫn đọc được phần tử đó.

Với mảng rỗng, chỉ số `-size` bằng 0 và phải báo lỗi.

### Trường hợp 4: Thêm 8 phần tử

Đầu vào:

```python
points = DynamicArray()

for i in range(8):
    points.append(i)

print(len(points))
print(points[7])
```

Kết quả:

```text
8
7
```

Sau 8 lần thêm:

- `_size = 8`
- `_capacity = 8`

Mảng vừa đầy nhưng chưa cần mở rộng. Khi thêm phần tử thứ 9, dung lượng mới tăng lên 16.

## 7. Kết luận

Bài có hai lỗi chính:

1. Dùng `_capacity` để đếm số phần tử và kiểm tra chỉ số, trong khi phải dùng `_size`.
2. Mở rộng thêm 2 ô mỗi lần khiến số lần chép dữ liệu quá nhiều.

Sau khi sửa, chương trình đếm đúng số điểm GPS, kiểm tra chỉ số đúng và giảm đáng kể số tham chiếu phải chép khi thêm nhiều điểm.
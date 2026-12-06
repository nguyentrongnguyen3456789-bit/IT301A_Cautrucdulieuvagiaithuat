# PHÂN TÍCH LỖI LỊCH TRỰC GRABBIKE

## 1. Lỗi trong hàm make_board

Code cũ:

```python
def make_board(days):
    return [[]] * days
```

Khi gọi `make_board(3)`, list bên ngoài có 3 phần tử nhưng cả 3 phần tử đều trỏ đến cùng một list con.

Sơ đồ:

```text
board
  |
  +----> [0] ----+
  +----> [1] ----+----> []
  +----> [2] ----+
```

Kiểm tra:

```python
board = make_board(3)
print(board[0] is board[1])
```

Kết quả:

```text
True
```

Điều này cho thấy hai ngày đang dùng chung một list.

**Cách sửa:**

```python
def make_board(days):
    return [[] for _ in range(days)]
```

Kiểm tra lại:

```python
board = make_board(3)
print(board[0] is board[1])
```

Kết quả:

```text
False
```

Như vậy, mỗi ngày đã có một list riêng.

## 2. Lỗi trong hàm remove_absent

Code cũ:

```python
def remove_absent(drivers, absent):
    for name in drivers:
        if name in absent:
            drivers.remove(name)
```

Dữ liệu ban đầu:

```python
drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
absent = ["Bình", "Chi"]
```

Chạy từng bước:

| Lượt | Tên đang xét | List sau khi xử lý |
|---|---|---|
| 1 | An | An, Bình, Chi, Dũng, Em |
| 2 | Bình | An, Chi, Dũng, Em |
| 3 | Dũng | An, Chi, Dũng, Em |
| 4 | Em | An, Chi, Dũng, Em |

**Nguyên nhân:** Khi xóa Bình, Chi bị dịch sang vị trí của Bình. Vòng lặp tiếp tục sang phần tử tiếp theo nên Chi bị bỏ qua.

Kết quả sai:

```text
['An', 'Chi', 'Dũng', 'Em']
```

### Trường hợp tên bị trùng

Dữ liệu:

```python
drivers = ["An", "An", "Bình", "An"]
absent = ["An"]
```

Kết quả của code cũ:

```text
['An', 'Bình']
```

Nguyên nhân là khi xóa một An, phần tử phía sau dịch sang trái nên một tên An bị bỏ qua.

## 3. Sửa hàm remove_absent

Code sửa:

```python
def remove_absent(drivers, absent):
    absent_set = set(absent)
    drivers[:] = [name for name in drivers if name not in absent_set]
```

Giải thích:

- `set(absent)`: Chuyển danh sách vắng thành tập hợp.
- `name not in absent_set`: Kiểm tra tài xế có vắng hay không.
- `drivers[:] =`: Cập nhật nội dung list cũ, không tạo ra một list mới để thay thế.

### Kiểm tra list có bị thay đổi không

```python
drivers = ["An", "Bình", "Chi", "Dũng", "Em"]

old_drivers = drivers

print(drivers is old_drivers)

remove_absent(drivers, ["Bình", "Chi"])

print(drivers)
print(drivers is old_drivers)
```

Kết quả:

```text
True
['An', 'Dũng', 'Em']
True
```

Hai kết quả True cho thấy list ban đầu vẫn được giữ nguyên.

### Độ phức tạp

- Tạo set: O(m).
- Duyệt danh sách tài xế: O(n).
- Cập nhật list: O(n).

Vậy độ phức tạp thời gian trung bình là **O(n + m)**.

## 4. Các trường hợp kiểm thử

**Trường hợp 1: Hai người vắng đứng liền nhau**

```python
drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
absent = ["Bình", "Chi"]
```

Kết quả:

```text
['An', 'Dũng', 'Em']
```

**Trường hợp 2: Tên bị trùng nhiều lần**

```python
drivers = ["An", "An", "Bình", "An"]
absent = ["An"]
```

Kết quả:

```text
['Bình']
```

**Trường hợp 3: Không có ai vắng**

```python
drivers = ["An", "Bình", "Chi"]
absent = []
```

Kết quả:

```text
['An', 'Bình', 'Chi']
```

**Trường hợp 4: Tất cả tài xế đều vắng**

```python
drivers = ["An", "Bình", "Chi"]
absent = ["An", "Bình", "Chi"]
```

Kết quả:

```text
[]
```

## 5. Kết luận

Bài có hai lỗi:

- Hàm `make_board` làm các ngày dùng chung một list.
- Hàm `remove_absent` vừa duyệt vừa xóa nên có phần tử bị bỏ qua.

Sau khi sửa, mỗi ngày có list riêng và có thể xóa tất cả tài xế vắng mà vẫn giữ nguyên list ban đầu.

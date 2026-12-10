
# PHÂN TÍCH BÀI: LỖI HÀNG CHỜ ĐÓNG GÓI TIKI

## 1. Vẽ chuỗi nút sau ba lần enqueue của mã hiện tại

Ban đầu:

- `head = None`
- `tail = None`
- `_size = 0`

Sau lần `enqueue("TK101")`:

```text
head
 |
 v
[TK101 | None]
 ^
 |
tail
```

Sau lần `enqueue("TK102")`:

```text
head
 |
 v
[TK101 | TK102] ---> [TK102 | None]
 ^
 |
tail
```

Lúc này `tail` vẫn trỏ vào TK101 vì code cũ không cập nhật `tail`.

Sau lần `enqueue("TK103")`:

```text
head
 |
 v
[TK101 | TK103] ---> [TK103 | None]
 ^
 |
tail
```

Nút TK102 bị mất liên kết vì câu lệnh:

```python
self.tail.next = node
```

đã ghi đè liên kết từ TK101 đến TK102 bằng liên kết từ TK101 đến TK103.

**Kết luận:** Sau ba lần enqueue, chuỗi thực tế chỉ còn TK101 và TK103. Biến `_size` vẫn tăng lên 3 nên số lượng không khớp với số nút có thể duyệt được.

## 2. Sửa enqueue và peek

### Sửa enqueue

Code cũ:

```python
def enqueue(self, order):
    node = Node(order)
    if self.tail is None:
        self.head = node
        self.tail = node
    else:
        self.tail.next = node
    self._size += 1
```

Lỗi nằm ở nhánh `else`: sau khi nối nút mới vào cuối hàng, chương trình không cập nhật `tail`.

Code đúng:

```python
def enqueue(self, order):
    node = Node(order)

    if self.tail is None:
        self.head = node
    else:
        self.tail.next = node

    self.tail = node
    self._size += 1
```

Sau khi sửa, `tail` luôn trỏ tới nút cuối cùng của hàng đợi.

### Sửa peek

Code cũ:

```python
def peek(self):
    if self.head is None:
        raise IndexError("hàng đợi rỗng")
    return self.tail.value
```

Lỗi vì `peek()` phải xem đơn đầu hàng, tức là đơn sẽ được đóng gói tiếp theo.

Code đúng:

```python
def peek(self):
    if self.head is None:
        raise IndexError("hàng đợi rỗng")
    return self.head.value
```

## 3. Chạy tay trường hợp hàng rỗng rồi thêm hai đơn

Sau khi sửa `enqueue()` và `peek()`, chuỗi nút ban đầu:

```text
head                         tail
 |                            |
 v                            v
[TK101] ---> [TK102] ---> [TK103] ---> None
```

Sau khi dequeue TK101:

```text
head                tail
 |                   |
 v                   v
[TK102] ---> [TK103] ---> None
```

Sau khi dequeue TK102:

```text
head       tail
 |          |
 v          v
[TK103] ---> None
```

Sau khi dequeue TK103:

```text
head = None
tail = TK103
```

Lúc này hàng đã rỗng nhưng `tail` vẫn trỏ tới nút TK103.

Khi enqueue TK104, chương trình kiểm tra `tail is None`. Vì `tail` vẫn khác None nên chạy nhánh:

```python
self.tail.next = node
```

Nút TK104 được nối vào sau TK103, nhưng `head` vẫn là None. Vì vậy không thể lấy được TK104 từ đầu hàng.

**Kết luận:** Cần sửa `dequeue()` để khi lấy nút cuối cùng, cả `head` và `tail` đều trở về `None`.

## 4. Sửa dequeue và giải thích tail is None

Code đúng:

```python
def dequeue(self):
    if self.head is None:
        raise IndexError("hàng đợi rỗng")

    value = self.head.value
    self.head = self.head.next
    self._size -= 1

    if self.head is None:
        self.tail = None

    return value
```

Khi lấy một đơn:

- Lưu giá trị của nút đầu.
- Di chuyển `head` sang nút tiếp theo.
- Giảm số lượng đơn.
- Nếu `head` bằng None thì hàng đã rỗng, cần đưa `tail` về None.

`enqueue()` dựa vào `tail is None` để nhận biết hàng rỗng vì theo quy ước của cấu trúc dữ liệu, hàng rỗng phải có cả `head` và `tail` bằng None.

Nếu hàng rỗng mà `tail` vẫn trỏ tới nút cũ, thao tác enqueue sẽ nối nút mới vào vị trí không còn thuộc hàng đợi và làm sai liên kết.

## 5. Độ phức tạp Big-O

| Thao tác | Có head và tail | Không có tail |
|---|---|---|
| enqueue | O(1) | O(n) |
| dequeue | O(1) | O(1) |
| peek | O(1) | O(1) |
| size | O(1) | O(1) |

Giải thích:

- `enqueue()` có `tail` nên nối nút mới trực tiếp vào cuối hàng, không cần duyệt.
- `dequeue()` lấy trực tiếp nút ở `head`.
- `peek()` truy cập trực tiếp giá trị tại `head`.
- `size()` trả về biến `_size` đã được cập nhật sau mỗi thao tác.

Nếu không có `tail`, mỗi lần enqueue phải duyệt từ `head` đến nút cuối để nối thêm nút mới, do đó mất O(n).

## 6. Bốn bộ dữ liệu thử và kết quả mong đợi

### Trường hợp 1: Hàng có một đơn

Thao tác:

```python
q.enqueue("TK101")
q.peek()
q.dequeue()
q.size()
```

Kết quả mong đợi:

- `peek()` trả về TK101.
- `dequeue()` trả về TK101.
- `size()` trả về 0.
- `head` và `tail` đều bằng None.

### Trường hợp 2: Lấy hết rồi thêm lại

Thao tác:

```python
q.enqueue("TK101")
q.dequeue()
q.enqueue("TK102")
q.peek()
```

Kết quả mong đợi:

- `dequeue()` trả về TK101.
- `peek()` trả về TK102.
- `size()` bằng 1.
- `head` và `tail` cùng trỏ tới nút TK102.

### Trường hợp 3: Peek khi hàng rỗng

Thao tác:

```python
q.peek()
```

Kết quả mong đợi:

```text
IndexError: hàng đợi rỗng
```

### Trường hợp 4: Thêm xen kẽ lấy

Thao tác:

```python
q.enqueue("TK101")
q.enqueue("TK102")
q.dequeue()
q.enqueue("TK103")
q.peek()
```

Kết quả mong đợi:

- `dequeue()` trả về TK101.
- `peek()` trả về TK102.
- Thứ tự hàng còn lại: TK102 → TK103.
- `size()` bằng 2.

## 7. Vì sao test kiểm tra q.tail is None sau khi lấy hết?

Khi lấy hết đơn, kết quả `dequeue()` có thể vẫn đúng vì chương trình đã lấy được đúng giá trị ở `head`.

Tuy nhiên, nếu quên cập nhật `tail = None`, hàng đợi rơi vào trạng thái không hợp lệ:

- `head = None`.
- `tail` vẫn trỏ tới nút cũ.

Lúc này, khi thêm đơn mới, `enqueue()` có thể nối đơn vào nút cũ thay vì tạo một hàng đợi mới.

Vì vậy, test kiểm tra `q.tail is None` để đảm bảo hàng đợi được đưa về trạng thái rỗng hoàn toàn, không chỉ đúng về kết quả trả về mà còn đúng về cấu trúc liên kết bên trong.

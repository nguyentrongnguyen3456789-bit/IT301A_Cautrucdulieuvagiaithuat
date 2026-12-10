
# PHÂN TÍCH BÀI 1: LỖI QUẢN LÝ CHỒNG THÙNG HÀNG TRÊN KỆ KHO TIKI

## 1. Chạy tay kịch bản với mã hiện tại

Ban đầu, ngăn xếp được khởi tạo bằng list rỗng:

```python
_items = []
```

Theo mã cũ, `push()` dùng `append()` để thêm vào cuối list, còn `pop()` dùng `pop(0)` để lấy phần tử đầu list.

| Thao tác | Giá trị `_items` sau thao tác | Giá trị trả về |
|---|---|---|
| Khởi tạo | `[]` | Không có |
| `push("TH01")` | `["TH01"]` | Không có |
| `push("TH02")` | `["TH01", "TH02"]` | Không có |
| `push("TH03")` | `["TH01", "TH02", "TH03"]` | Không có |
| `peek()` | `["TH01", "TH02", "TH03"]` | TH01 |
| `pop()` | `["TH02", "TH03"]` | TH01 |
| `peek()` | `["TH02", "TH03"]` | TH02 |
| `pop()` | `["TH03"]` | TH02 |
| `pop()` | `[]` | TH03 |
| `peek()` | `[]` | Phát sinh IndexError |

Mã hiện tại coi phần tử đầu list là thùng trên cùng. Vì vậy, sau khi xếp TH01, TH02, TH03 thì chương trình lại xem TH01 là thùng trên cùng, không đúng với nghiệp vụ.

## 2. Vị trí đỉnh ngăn xếp

Mã hiện tại:

```python
self._items.append(box)
self._items.pop(0)
```

- `append(box)` thêm thùng vào cuối list.
- `pop(0)` lấy thùng ở đầu list.

Như vậy, `push()` và `pop()` đang thao tác ở hai đầu khác nhau. Điều này làm thứ tự lấy ra không tuân theo LIFO (Last In, First Out – vào sau, ra trước).

Để đúng với LIFO, cần đặt đỉnh ngăn xếp ở cuối list và thực hiện cả hai thao tác tại đó:

```python
self._items.append(box)
self._items.pop()
```

Khi đó, thùng được thêm sau cùng sẽ được lấy ra trước.

## 3. Độ phức tạp Big-O

Với ngăn xếp có n thùng:

**Trước khi sửa:**

- `push()` dùng `append()`: O(1) trung bình.
- `pop(0)`: O(n), vì các phần tử còn lại phải dịch chuyển vị trí.
- Lấy hết n thùng: O(n²).

Tổng số tham chiếu phải dịch chuyển khi lấy hết chồng là:

\[
(n-1)+(n-2)+...+1+0=\frac{n(n-1)}{2}
\]

**Sau khi sửa:**

- `push()` dùng `append()`: O(1) trung bình.
- `pop()` ở cuối list: O(1) trung bình.
- `peek()` lấy phần tử cuối: O(1).
- Lấy hết n thùng: O(n), vì mỗi lần lấy chỉ mất O(1) và thực hiện n lần.

| Thao tác | Trước khi sửa | Sau khi sửa |
|---|---|---|
| `push()` | O(1) trung bình | O(1) trung bình |
| `pop()` | O(n) | O(1) trung bình |
| `peek()` | O(1) nếu có phần tử | O(1) |
| Lấy hết n thùng | O(n²) | O(n) |

## 4. Nguyên nhân lỗi peek() trên chồng rỗng

Mã cũ:

```python
def peek(self):
    return self._items[0]
```

Khi list rỗng, không tồn tại phần tử ở vị trí 0. Vì vậy Python phát sinh `IndexError: list index out of range`.

Theo đặc tả, phương thức phải tự kiểm tra ngăn xếp rỗng và báo đúng thông báo `IndexError("ngăn xếp rỗng")`.

Cách sửa:

```python
def peek(self):
    if self.is_empty():
        raise IndexError("ngăn xếp rỗng")
    return self._items[-1]
```

Việc dùng `[-1]` giúp xem thùng ở cuối list mà không lấy thùng ra.

## 5. Các thứ tự lấy thùng có thể xảy ra

Giả sử các thao tác `push` đưa TH01, TH02, TH03 vào theo thứ tự đó. Nhân viên được phép xen kẽ thao tác thêm và lấy, nhưng phải giữ đúng nguyên tắc LIFO.

Có 5 thứ tự lấy hết ba thùng có thể xảy ra:

1. TH01 → TH02 → TH03
2. TH01 → TH03 → TH02
3. TH02 → TH01 → TH03
4. TH02 → TH03 → TH01
5. TH03 → TH02 → TH01

Thứ tự TH03 → TH01 → TH02 không thể xảy ra. Khi TH03 được lấy ra, TH02 vẫn nằm trên TH01 nên phải lấy TH02 trước TH01.

**Kết luận:** Thứ tự TH01 → TH02 → TH03 vẫn có thể xảy ra nếu nhân viên vừa thêm vừa lấy xen kẽ. Ví dụ: `push(TH01)`, `pop()`, `push(TH02)`, `pop()`, `push(TH03)`, `pop()`.

## 6. Bốn bộ dữ liệu thử và kết quả mong đợi

### Trường hợp 1: Chồng rỗng

- Thao tác: Khởi tạo `BoxStack`, gọi `pop()`.
- Kết quả mong đợi: Phát sinh `IndexError("ngăn xếp rỗng")`.
- Nếu gọi `peek()` trên chồng rỗng cũng phải nhận đúng lỗi này.

### Trường hợp 2: Chồng có một thùng

- Thao tác: `push("TH01")`, gọi `peek()`, sau đó gọi `pop()`.
- Kết quả mong đợi: `peek()` trả về `TH01` và không làm thay đổi chồng; `pop()` trả về `TH01`; sau đó `is_empty()` trả về `True` và `size()` trả về `0`.

### Trường hợp 3: Push sau khi đã pop

- Thao tác: `push("TH01")`, `pop()`, `push("TH02")`, gọi `peek()`.
- Kết quả mong đợi: `pop()` đầu tiên trả về `TH01`; `peek()` sau đó trả về `TH02`; kích thước ngăn xếp là `1`.

### Trường hợp 4: Peek liên tiếp hai lần

- Thao tác: `push("TH01")`, `push("TH02")`, gọi `peek()` hai lần.
- Kết quả mong đợi: Cả hai lần đều trả về `TH02`; kích thước vẫn là `2`. `peek()` chỉ xem phần tử trên cùng, không lấy phần tử ra.

## 7. Nếu chuyển sang cài đặt bằng danh sách liên kết

Nếu cài đặt Stack bằng danh sách liên kết đơn, nên đặt đỉnh ngăn xếp tại `head`.

Lý do:

- Thêm node vào đầu (`head`): O(1).
- Lấy node ở đầu (`head`): O(1).
- Xem node đầu (`head`): O(1).

Nếu đặt đỉnh ở `tail`, với danh sách liên kết đơn, muốn xóa node cuối thường phải duyệt từ `head` để tìm node đứng trước `tail`, nên mất O(n).

Máy quét không cần sửa nếu lớp cài đặt mới vẫn giữ nguyên giao diện và hành vi của các phương thức `push(box)`, `pop()`, `peek()`, `is_empty()` và `size()`. Đây là lợi ích của ADT: có thể thay đổi cách cài đặt bên trong mà không làm thay đổi cách chương trình bên ngoài sử dụng ngăn xếp.

# Phân tích và thiết kế: lịch khám Tâm Anh

Lịch khám là một list `visits`, mỗi phần tử là `(mã bác sĩ, giờ, mã bệnh nhân)`, đã xếp theo mã bác sĩ rồi theo giờ. Vì đã xếp nên các lượt của một bác sĩ nằm liền nhau, và ta dùng được tìm kiếm nhị phân.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch | Không có | Mỗi dòng `<vị trí>. <bác sĩ> \| <giờ> \| <bệnh nhân>`, vị trí từ 0 | Lịch rỗng thì không in dòng nào |
| 2. Tra bác sĩ | Mã bác sĩ (`str`) | Các lượt của bác sĩ và `<bác sĩ>: <k> lượt khám, từ vị trí <i> đến <j>` | Chưa có lịch: `<bác sĩ>: chưa có lượt khám (vị trí chèn <i>)`. Sai mã: `Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số` |
| 3. Thêm lượt | Mã bác sĩ, giờ, mã bệnh nhân (đều là `str`) | `Đã thêm <bác sĩ> lúc <giờ> ở vị trí <i>` | Xem bảng lỗi bên dưới. Có lỗi thì không thêm |
| 4. Thoát | Không có | `Lịch có <n> lượt khám. Tạm biệt!` | Không có |

Lỗi khi thêm (in sau `Lỗi:`), kiểm tra theo thứ tự từ trên xuống:

| Trường hợp | Thông báo |
|---|---|
| Sai mã bác sĩ | `Mã bác sĩ phải có dạng BS và 3 chữ số` |
| Sai giờ | `Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00` |
| Sai mã bệnh nhân | `Mã bệnh nhân phải có dạng BN và 4 chữ số` |
| Trùng giờ | `Bác sĩ <mã> đã có lịch lúc <giờ>` |

Chọn menu ngoài 1-4 thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`

Kết quả trong các bẫy (trên dữ liệu mẫu 8 lượt):

| Bẫy | Trường hợp | `(first_position, after_last)` | Số lượt |
|---|---|---|---|
| 1 | BS104 (nhiều lượt liền nhau) | (2, 5) | 3 |
| 2 | BS101 (đầu lịch) | (0, 2) | 2 |
| 2 | BS112 (cuối lịch) | (6, 8) | 2 |
| 3 | BS105 (chưa có, ở giữa) | (5, 5) | 0 |
| 3 | BS100 (nhỏ hơn mọi mã) | (0, 0) | 0 |
| 3 | BS120 (lớn hơn mọi mã) | (8, 8) | 0 |
| 3 | Lịch rỗng | (0, 0) | 0 |

Bẫy 4 (thêm đúng chỗ), mỗi dòng tính trên dữ liệu mẫu ban đầu:

| Thêm cho BS104 lúc | Vị trí chèn |
|---|---|
| 07:00 (sớm nhất) | 2 |
| 09:15 (ở giữa) | 3 |
| 16:00 (muộn nhất) | 5 |
| 10:00 (trùng giờ) | Không thêm, báo lỗi |

Bẫy 5 (200.000 lượt, 20.000 lần tra): mỗi lần tra chỉ khoảng 18 bước chia đôi cho một vị trí, không duyệt cả lịch.

## 2. Luồng chương trình

```
visits = make_visits()
lặp:
    in menu, đọc lựa chọn
    nếu chọn 1:
        in toàn bộ lịch
    nếu chọn 2:
        nhập mã bác sĩ, kiểm tra mã
        start, rows = visits_of(visits, mã)
        nếu rows không rỗng: in các lượt và số lượt
        ngược lại: in "chưa có lượt khám", vị trí chèn = start
    nếu chọn 3:
        nhập mã bác sĩ, giờ, mã bệnh nhân
        add_visit: kiểm tra dữ liệu, tìm chỗ, chèn
        in "Đã thêm ..."
    nếu chọn 4:
        thoát vòng lặp
    khác:
        in "Lựa chọn không hợp lệ..."
    nếu có ValueError: in "Lỗi: ..." rồi quay lại menu
in "Lịch có <n> lượt khám. Tạm biệt!"
```

Các hàm trong `lich_kham.py` không gọi `input()`, `print()`. Khi dữ liệu sai thì hàm `raise ValueError`, còn `main.py` bắt lỗi và in ra. Nếu người dùng bấm Ctrl+D hoặc Ctrl+C thì chương trình thoát bình thường.

## 3. first_position và after_last: giải thuật, chạy tay

### first_position (vị trí đầu tiên có mã `>= doctor`)

1. Đặt `lo = 0`, `hi = len(visits)`.
2. Khi `lo < hi`: lấy `mid = (lo + hi) // 2`.
3. Nếu `visits[mid][0] >= doctor` thì `hi = mid` (mid có thể là đáp án, tìm tiếp bên trái).
4. Ngược lại `lo = mid + 1` (mid còn nhỏ hơn, tìm bên phải).
5. Khi `lo == hi` thì trả `lo`.

### after_last (vị trí đầu tiên có mã `> doctor`)

Làm giống hệt, **chỉ khác bước 3**: điều kiện là `visits[mid][0] > doctor` thay vì `>=`.

- Với `>=`: gặp đúng bác sĩ thì đi sang **trái**, nên tới được lượt đầu tiên.
- Với `>`: gặp đúng bác sĩ thì đi sang **phải**, nên tới được vị trí ngay sau lượt cuối.

Số lượt khám = `after_last - first_position`.

### Chạy tay

Mã bác sĩ theo vị trí:

| Vị trí | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Mã | BS101 | BS101 | BS104 | BS104 | BS104 | BS108 | BS112 | BS112 |

**first_position, BS104**

| lo | hi | mid | visits[mid][0] | `>= BS104`? | Cập nhật |
|---|---|---|---|---|---|
| 0 | 8 | 4 | BS104 | Đúng | hi = 4 |
| 0 | 4 | 2 | BS104 | Đúng | hi = 2 |
| 0 | 2 | 1 | BS101 | Sai | lo = 2 |

`lo = hi = 2`, trả về **2**.

**after_last, BS104**

| lo | hi | mid | visits[mid][0] | `> BS104`? | Cập nhật |
|---|---|---|---|---|---|
| 0 | 8 | 4 | BS104 | Sai | lo = 5 |
| 5 | 8 | 6 | BS112 | Đúng | hi = 6 |
| 5 | 6 | 5 | BS108 | Đúng | hi = 5 |

Trả về **5**. Vậy BS104 có 5 - 2 = 3 lượt, từ vị trí 2 đến 4.

**first_position, BS105**

| lo | hi | mid | visits[mid][0] | `>= BS105`? | Cập nhật |
|---|---|---|---|---|---|
| 0 | 8 | 4 | BS104 | Sai | lo = 5 |
| 5 | 8 | 6 | BS112 | Đúng | hi = 6 |
| 5 | 6 | 5 | BS108 | Đúng | hi = 5 |

Trả về **5**.

**after_last, BS105**

| lo | hi | mid | visits[mid][0] | `> BS105`? | Cập nhật |
|---|---|---|---|---|---|
| 0 | 8 | 4 | BS104 | Sai | lo = 5 |
| 5 | 8 | 6 | BS112 | Đúng | hi = 6 |
| 5 | 6 | 5 | BS108 | Đúng | hi = 5 |

Trả về **5**. Vậy BS105 có 5 - 5 = 0 lượt, vị trí chèn là 5.

## 4. So với cách "gặp là dừng rồi đi hai phía"

Cách cũ tìm nhị phân, gặp một lượt bất kỳ của bác sĩ thì dừng, sau đó đi ngược và đi xuôi từng dòng.

**Chậm:** tìm được một lượt mất O(log n), nhưng gom các lượt còn lại phải đi thêm k bước (k là số lượt của bác sĩ). Tổng là O(log n + k). Nếu một bác sĩ chiếm gần hết lịch thì k gần bằng n, thành O(n). Kể cả khi chỉ cần **đếm** số lượt vẫn phải đi hết k dòng.

**Dễ sót:** lượt gặp đầu tiên có thể nằm giữa nhóm, nên phải tự viết hai vòng lặp và tự chặn hai đầu list. Ví dụ viết điều kiện đi ngược là `while i > 0` rồi lấy từ `i + 1`, thì với BS101 (bắt đầu ở vị trí 0) sẽ bị sót lượt đầu.

**Cách mới:** hai lần tìm nhị phân cho thẳng hai đầu đoạn, không phải đi từng dòng.

| Việc cần làm | Cách cũ | Cách mới |
|---|---|---|
| Đếm số lượt | O(log n + k) | O(log n) |
| Lấy ra k lượt | O(log n + k) | O(log n + k) |

Khi cần in ra k lượt thì cách nào cũng tốn ít nhất k bước. Cách mới lấy đoạn bằng một lệnh cắt `visits[start:end]`, không cần so sánh mã từng dòng.

## 5. Thêm lượt khám và Big-O

### Cách add_visit tìm chỗ chèn

1. Kiểm tra mã bác sĩ, giờ, mã bệnh nhân. Sai thì báo lỗi ngay.
2. Lấy `start = first_position`, `end = after_last`. Đoạn của bác sĩ là từ `start` đến `end - 1`.
3. Tìm nhị phân **theo giờ** chỉ trong đoạn đó: tìm vị trí đầu tiên có giờ `>=` giờ mới. Giờ dạng `HH:MM` đủ 2 chữ số nên so sánh chuỗi là đúng.
4. Nếu vị trí tìm được còn nằm trong đoạn và giờ bằng giờ mới thì báo trùng lịch.
5. Ngược lại `visits.insert(vị trí, lượt mới)`.

Bác sĩ chưa có lịch thì `start == end`, vòng lặp ở bước 3 không chạy và chèn luôn tại `start`.

Ví dụ thêm BS104 lúc 09:15: đoạn là vị trí 2 đến 4 (08:30, 10:00, 14:00). Giờ đầu tiên `>= 09:15` là 10:00 ở vị trí 3, nên chèn vào vị trí 3.

### Big-O

| Thao tác | Big-O | Giải thích |
|---|---|---|
| first_position, after_last | O(log n) | Mỗi bước bỏ đi một nửa |
| visits_of | O(log n + k) | Hai lần tìm, rồi cắt ra k lượt |
| Tìm chỗ chèn | O(log n) | Hai lần tìm theo mã, một lần tìm theo giờ |
| add_visit | O(n) | `insert` phải dời các phần tử phía sau |

Tìm chỗ chèn thì nhanh, nhưng chèn vào giữa list vẫn tốn O(n) ở trường hợp xấu nhất.

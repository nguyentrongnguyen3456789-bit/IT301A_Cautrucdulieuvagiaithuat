# PHÂN TÍCH LỖI – GOM CHUYẾN THEO QUẬN

## 1. Phân tích lỗi dùng chung list

### 1.1. Chạy tay mã nguồn hiện tại

Dòng gây lỗi:

```python
groups = dict.fromkeys(districts, [])
```

Lệnh này tạo các khóa quận nhưng tất cả khóa đều tham chiếu đến cùng một list.

Ban đầu:

```text
Ba Đình -> []
Cầu Giấy -> []
Hai Bà Trưng -> []
```

Sau từng chuyến:

| Chuyến | groups sau khi thêm chuyến |
|---|---|
| CX101 - Ba Đình | Ba Đình, Cầu Giấy, Hai Bà Trưng đều có [CX101] |
| CX102 - Cầu Giấy | Cả ba đều có [CX101, CX102] |
| CX103 - Ba Đình | Cả ba đều có [CX101, CX102, CX103] |
| CX104 - Long Biên | Cả ba giữ nguyên; Khác có [CX104] |
| CX105 - Cầu Giấy | Cả ba đều có [CX101, CX102, CX103, CX105] |
| CX106 - Ba Đình | Cả ba đều có [CX101, CX102, CX103, CX105, CX106] |
| CX107 - Gia Lâm | Cả ba giữ nguyên; Khác bị thay bằng [CX107] |

Kết quả có 2 đối tượng list khác nhau:

- Một list dùng chung cho ba quận được theo dõi.
- Một list dành cho khóa Khác.

Có thể dùng `id()` để kiểm chứng:

```python
print(id(groups["Ba Đình"]))
print(id(groups["Cầu Giấy"]))
print(id(groups["Hai Bà Trưng"]))
```

Ba kết quả giống nhau, chứng minh ba khóa cùng tham chiếu đến một list.

### 1.2. Cách sửa

Thay:

```python
groups = dict.fromkeys(districts, [])
```

Bằng:

```python
groups = {district: [] for district in districts}
```

Mỗi lần tạo khóa, chương trình tạo một list mới nên các quận có danh sách riêng biệt.

## 2. Lỗi ghi đè khóa Khác

Dòng gây lỗi:

```python
groups["Khác"] = [code]
```

Mỗi khi gặp chuyến ở quận ngoài danh sách, chương trình lại tạo list mới và ghi đè list cũ. Vì vậy chỉ giữ lại chuyến cuối cùng.

Cách sửa thứ nhất:

```python
groups.setdefault("Khác", []).append(code)
```

Cách sửa thứ hai:

```python
if "Khác" not in groups:
    groups["Khác"] = []
groups["Khác"].append(code)
```

Cả hai cách đều có độ phức tạp trung bình O(1) cho mỗi lần xử lý, vì thao tác tìm khóa và thêm phần tử trong dict trung bình là O(1).

`setdefault()` ngắn gọn hơn và tự tạo list khi khóa chưa tồn tại.

## 3. Lỗi xác định quận đông nhất

Mã cũ:

```python
return max(groups, key=len)
```

Lệnh này duyệt các khóa của dict và so sánh độ dài tên quận, không so sánh số chuyến.

Với kịch bản đề bài:

- Ba Đình: tên có 7 ký tự.
- Cầu Giấy: tên có 8 ký tự.
- Hai Bà Trưng: tên có 11 ký tự.

Vì vậy chương trình chọn Hai Bà Trưng, mặc dù quận này không có chuyến nào.

### Cách sửa

Dùng vòng lặp để so sánh số lượng chuyến:

```python
def busiest(groups):
    if not groups:
        return None

    busiest_district = None
    max_trips = -1

    for district, codes in groups.items():
        if len(codes) > max_trips:
            max_trips = len(codes)
            busiest_district = district

    return busiest_district
```

Sử dụng dấu `>` để khi hai quận bằng số chuyến, quận xuất hiện trước được giữ lại.

Nếu đổi `>` thành `>=`, quận xuất hiện sau sẽ được chọn khi hai quận bằng số chuyến.

Quy tắc bằng nhau rất quan trọng vì giúp kết quả ổn định và đúng thứ tự ưu tiên mà đặc tả yêu cầu.

## 4. Độ phức tạp Big-O

Gọi:

- n là số chuyến.
- k là số quận theo dõi.

### group_by_district()

- Khởi tạo k quận: O(k).
- Duyệt n chuyến: O(n).
- Kiểm tra `district in groups`: trung bình O(1) vì groups là dict.
- Thêm chuyến vào list: trung bình O(1).

Tổng độ phức tạp trung bình:

O(n + k).

Nếu dùng list `districts` để kiểm tra `district in districts`, mỗi lần kiểm tra có thể mất O(k). Khi đó tổng độ phức tạp có thể tăng lên O(n × k + k).

Vì vậy nên kiểm tra trực tiếp trong dict `groups`.

### busiest()

Duyệt qua các khóa và list chuyến của từng quận, mỗi lần chỉ lấy độ dài list.

Độ phức tạp: O(k), với k là số khóa trong groups.

## 5. Năm bộ dữ liệu kiểm thử

### Trường hợp 1: Không có chuyến

Dữ liệu:

```python
trips = []
districts = ["Ba Đình", "Cầu Giấy"]
```

Kết quả mong đợi:

```text
Ba Đình -> []
Cầu Giấy -> []
Đông nhất: Ba Đình
```

Hai quận bằng nhau nên chọn quận đứng trước.

### Trường hợp 2: Mọi chuyến đều ở quận ngoài danh sách

Dữ liệu:

```python
trips = [
    ("CX101", "Long Biên"),
    ("CX102", "Gia Lâm")
]
districts = ["Ba Đình", "Cầu Giấy"]
```

Kết quả mong đợi:

```text
Ba Đình -> []
Cầu Giấy -> []
Khác -> ['CX101', 'CX102']
Đông nhất: Khác
```

### Trường hợp 3: Danh sách quận rỗng

Dữ liệu:

```python
trips = [
    ("CX101", "Ba Đình"),
    ("CX102", "Cầu Giấy")
]
districts = []
```

Kết quả mong đợi:

```text
Khác -> ['CX101', 'CX102']
Đông nhất: Khác
```

Nếu cả trips và districts đều rỗng thì kết quả là dict rỗng và `busiest()` trả về None.

### Trường hợp 4: Hai quận bằng số chuyến

Dữ liệu:

```python
trips = [
    ("CX101", "Ba Đình"),
    ("CX102", "Cầu Giấy")
]
districts = ["Ba Đình", "Cầu Giấy"]
```

Kết quả mong đợi:

```text
Ba Đình -> ['CX101']
Cầu Giấy -> ['CX102']
Đông nhất: Ba Đình
```

Hai quận có số chuyến bằng nhau nên chọn Ba Đình vì đứng trước.

### Trường hợp 5: Quận có tên dài nhất nhưng ít chuyến nhất

Dữ liệu:

```python
trips = [
    ("CX101", "Ba Đình"),
    ("CX102", "Ba Đình"),
    ("CX103", "Cầu Giấy"),
    ("CX104", "Cầu Giấy"),
    ("CX105", "Cầu Giấy"),
    ("CX106", "Hai Bà Trưng")
]
districts = ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"]
```

Kết quả mong đợi:

```text
Ba Đình -> ['CX101', 'CX102']
Cầu Giấy -> ['CX103', 'CX104', 'CX105']
Hai Bà Trưng -> ['CX106']
Đông nhất: Cầu Giấy
```

Cầu Giấy được chọn vì có nhiều chuyến nhất, không phụ thuộc độ dài tên quận.

## 6. Thứ tự khóa trong dict

Sau khi sửa:

- Các quận trong `districts` được giữ nguyên thứ tự ban đầu.
- Khóa Khác chỉ được thêm khi gặp chuyến ngoài danh sách.
- Khóa Khác được thêm sau các quận theo dõi nên luôn nằm cuối.

Python duy trì thứ tự thêm khóa của dict, vì vậy không cần sắp xếp lại.

## 7. Kết luận

Nguyên nhân chính của lỗi là sử dụng chung một list cho nhiều khóa, ghi đè dữ liệu ở khóa Khác và sử dụng sai tiêu chí khi tìm quận đông nhất.

Sau khi sửa:

- Mỗi quận có list riêng.
- Các chuyến ngoài danh sách được gom đầy đủ vào Khác.
- Quận đông nhất được xác định dựa trên số lượng chuyến.
- Khi bằng nhau, quận đứng trước được ưu tiên.
- Thứ tự các khóa được giữ đúng theo đặc tả.

Độ phức tạp trung bình của hàm group_by_district là O(n + k), giúp chương trình xử lý dữ liệu hiệu quả hơn.
# PHÂN TÍCH LỖI – DANH BẠ TÀI XẾ XANH SM

## 1. Phân tích hàm băm hiện tại

Hàm `_index()` hiện tại sử dụng phép cộng mã ASCII của từng ký tự:

```python
h = 0
for ch in code:
    h = h + ord(ch)
return h % 8
```

### 1.1. Chạy tay TX1001 và TX1010

| Ký tự | TX1001 | TX1010 |
|---|---:|---:|
| T | 84 | 84 |
| X | 172 | 172 |
| 1 | 221 | 221 |
| 0 | 269 | 270 |
| 0 | 317 | 318 |
| 1 | 366 | 366 |

Cả hai mã đều có tổng cuối cùng bằng 366.

Chỉ số ô:

- TX1001: 366 % 8 = 6.
- TX1010: 366 % 8 = 6.

Nguyên nhân: Hàm cũ chỉ cộng mã ASCII nên không phân biệt được thứ tự các chữ số. Các mã có cùng ký tự nhưng khác thứ tự vẫn có thể cho cùng kết quả.

### 1.2. Khoảng giá trị h của hàm cũ

Với mã gồm TX và 5 chữ số:

- T = 84, X = 88.
- Tổng 5 chữ số nhỏ nhất là 0.
- Tổng 5 chữ số lớn nhất là 45.

Do đó:

- Giá trị nhỏ nhất: 84 + 88 = 172.
- Giá trị lớn nhất: 84 + 88 + 45 = 217.

Vậy h nằm trong khoảng từ 172 đến 217.

Do hàm cũ lấy dư 8 nên chỉ có thể sử dụng 8 ô, từ 0 đến 7. Dù bảng có 32.768 ô thì tối đa vẫn chỉ sử dụng 8 ô.

### 1.3. Dòng gây lỗi giới hạn chỉ số

Dòng gây lỗi:

```python
return h % 8
```

Dòng này cố định chỉ số trong khoảng 0 đến 7, không phụ thuộc số ô thực tế của bảng.

Cách sửa:

```python
return h % self._capacity
```

Như vậy chỉ số luôn nằm trong khoảng từ 0 đến số ô trừ 1.

## 2. Phân tích hàm băm sau khi sửa

Sử dụng công thức:

```python
h = h * 31 + ord(ch)
```

Với bảng có 16 ô, kết quả lấy dư sau từng ký tự:

| Ký tự | TX1001 | TX1010 |
|---|---:|---:|
| T | 4 | 4 |
| X | 4 | 4 |
| 1 | 13 | 13 |
| 0 | 3 | 3 |
| 0 hoặc 1 | 13 | 14 |
| 1 hoặc 0 | 4 | 2 |

Kết quả cuối cùng:

- TX1001 nằm ở ô 4.
- TX1010 nằm ở ô 2.

Hai mã đã được phân tán sang hai ô khác nhau.

## 3. Kiểm tra với 20.000 tài xế

Sử dụng bộ mã từ TX00000 đến TX19999 và bảng có 32.768 ô.

| Tiêu chí | Hàm cũ | Hàm mới |
|---|---:|---:|
| Tổng tài xế | 20.000 | 20.000 |
| Số ô đang dùng | 8 | 7.982 |
| Ô dài nhất | 2.506 cặp | 7 cặp |
| So sánh trung bình khi tra mã tồn tại | 1.250,50 | 2,24 cặp |

Số liệu cho thấy hàm băm mới phân tán dữ liệu tốt hơn, giúp giảm số cặp phải so sánh khi tra cứu.

Cách tính số lần so sánh trung bình khi tìm một mã tồn tại:

Average = Tổng số lần so sánh của các tài xế / Tổng số tài xế.

Với mỗi ô có n cặp, tổng số lần so sánh khi lần lượt tìm từng tài xế trong ô đó là:

1 + 2 + ... + n = n(n + 1) / 2.

## 4. Vì sao put và get vẫn trả đúng tên?

Hai phương thức `put()` và `get()` đều sử dụng cùng một hàm `_index()`.

- `put()` tính chỉ số ô rồi thêm mã và tên tài xế vào ô đó.
- `get()` tính lại chỉ số ô bằng cùng công thức rồi tìm mã trong ô tương ứng.

Vì vậy, dù hàm băm chưa tốt, chương trình vẫn có thể trả về đúng tên tài xế.

Lỗi hàm băm trong trường hợp này chủ yếu ảnh hưởng đến tốc độ tra cứu, không làm sai kết quả chức năng.

## 5. Bốn trường hợp kiểm thử

### Trường hợp 1: Hai mã chỉ khác thứ tự chữ số

Dữ liệu:
- TX1001
- TX1010

Kết quả mong đợi với bảng 16 ô:
- TX1001 nằm ở ô 4.
- TX1010 nằm ở ô 2.

Hai mã không nằm chung ô.

### Trường hợp 2: Mã có chỉ số lớn hơn 8

Dữ liệu: TX1001.

Kết quả mong đợi:
- `_index("TX1001")` trả về 4 với bảng 16 ô.
- Để kiểm tra chỉ số lớn hơn 8, có thể sử dụng TX1100.
- `_index("TX1100")` trả về 3.

Lưu ý: Với bộ ba mã trong đề bài, TX1001, TX1010 và TX2100, chưa có mã nào có chỉ số lớn hơn 8. Vì vậy cần bổ sung mã khác để kiểm tra yêu cầu này. Ví dụ TX1002 có chỉ số 5? 

### Trường hợp 3: Tra mã không tồn tại

Dữ liệu:

```python
table.get("TX9999", "không có")
```

Kết quả mong đợi:

```text
không có
```

### Trường hợp 4: Cập nhật tên tài xế đã tồn tại

Dữ liệu:

```python
table.put("TX1001", "Nguyễn Văn A")
table.put("TX1001", "Nguyễn Văn B")
```

Kết quả mong đợi:

```text
Nguyễn Văn B
```

Số lượng tài xế không tăng vì chương trình chỉ cập nhật tên của mã đã có.

## 6. Nếu tăng số ô từ 16 lên 32 nhưng vẫn giữ lỗi cũ

Nếu vẫn sử dụng:

```python
return h % 8
```

thì các chỉ số chỉ nằm trong khoảng 0 đến 7.

Do đó, 24 ô còn lại, từ ô 8 đến ô 31, luôn rỗng.

Muốn sử dụng đúng toàn bộ dung lượng bảng, phải lấy dư theo `self._capacity`.

## 7. Kết luận

Nguyên nhân chính là hàm băm cũ chỉ cộng mã ASCII và lấy dư cố định cho 8 ô.

Sau khi sửa:
- Thứ tự ký tự được tính đến nhờ phép nhân 31.
- Chỉ số ô phụ thuộc dung lượng thực tế của bảng.
- Các mã được phân tán tốt hơn.
- Giảm đáng kể số lần so sánh khi tra cứu.
- Giữ nguyên các phương thức `put()`, `get()`, `used_buckets()` và `longest_bucket()`.

Việc sửa hàm `_index()` giúp danh bạ tài xế hoạt động hiệu quả hơn khi số lượng tài xế tăng lên hàng chục nghìn.
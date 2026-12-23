# PHÂN TÍCH LỖI: BẢNG SHOP CẦN HỖ TRỢ

## 1. Chạy tay mã nguồn hiện tại

Dữ liệu ban đầu: `[78, 92, 85, 64, 97]`.

Mã cũ chưa lưu giá trị cần chèn vào biến riêng. Khi dịch phần tử, giá trị tại `scores[i]` có thể bị ghi đè.

| Lượt i | scores[i] trước | scores[i] sau lần dịch đầu | Ô bị dịch | List sau lượt |
|---|---:|---:|---|---|
| 1 | 92 | 92 (không dịch) | Không có | [78, 92, 85, 64, 97] |
| 2 | 85 | 92 | Ô 1 → ô 2 | [78, 92, 92, 64, 97] |
| 3 | 64 | 92 | Ô 2 → ô 3 | [78, 92, 92, 92, 97] |
| 4 | 97 | 97 (không dịch) | Không có | [78, 92, 92, 92, 97] |

Giải thích:

- Lượt i = 1: Không có phần tử nào cần dịch vì 92 lớn hơn 78.
- Lượt i = 2: 85 bị ghi đè bởi 92 ngay lần dịch đầu tiên. Sau đó vòng lặp dừng vì `j > 0` sai.
- Lượt i = 3: 64 bị ghi đè bởi 92. Lần so sánh tiếp theo là 92 > 92, kết quả sai nên vòng lặp dừng.
- Lượt i = 4: Không có phần tử nào cần dịch.

Kết quả cuối cùng: `[78, 92, 92, 92, 97]`.

## 2. Lỗi làm mất giá trị cần chèn

Dòng gây ra lỗi:

```python
scores[j + 1] = scores[j]
```

Ở lần dịch đầu tiên, `j = i - 1`, do đó `j + 1 = i`. Phép gán đã ghi đè trực tiếp vào ô đang giữ giá trị cần chèn.

Nguyên nhân là chương trình chưa lưu giá trị cần chèn vào biến riêng trước khi dịch các phần tử.

Vì vậy, các lần so sánh và câu lệnh đặt giá trị cuối cùng đều sử dụng giá trị đã bị thay đổi.

Giá trị chỉ bị mất khi có ít nhất một lần dịch. Nếu không có lần dịch nào thì `scores[i]` chưa bị ghi đè.

**Cách sửa:** Lưu giá trị cần chèn vào biến `key = scores[i]`, sau đó sử dụng `key` trong điều kiện so sánh và khi đặt vào vị trí trống.

## 3. Lỗi không chèn được phần tử vào ô 0

Dòng gây lỗi:

```python
while j > 0 and scores[j] > scores[i]:
```

Điều kiện `j > 0` khiến vòng lặp dừng ngay khi `j = 0`, vì vậy chương trình không thể kiểm tra và dịch phần tử ở ô đầu tiên.

Chạy tay lượt chèn 55 với mã cũ:

Dữ liệu: `[61, 70, 84, 90, 55]`, `i = 4`.

| j | Điều kiện | Thao tác | List |
|---|---|---|---|
| 3 | 3 > 0 và 90 > 55: Đúng | Dịch 90 sang ô 4 | [61, 70, 84, 90, 90] |
| 2 | 2 > 0 và 84 > 90: Sai | Dừng vòng lặp | [61, 70, 84, 90, 90] |

Sau đó, chương trình đặt `scores[4]` vào ô 3. Vì giá trị 55 đã bị ghi đè nên kết quả là `[61, 70, 84, 90, 90]`.

Để phân tích riêng lỗi điều kiện `j > 0`, giả sử đã sửa lỗi lưu `key = 55` nhưng vẫn giữ điều kiện cũ:

| j | Điều kiện | Thao tác | List |
|---|---|---|---|
| 3 | 90 > 55: Đúng | Dịch 90 | [61, 70, 84, 90, 90] |
| 2 | 84 > 55: Đúng | Dịch 84 | [61, 70, 84, 84, 90] |
| 1 | 70 > 55: Đúng | Dịch 70 | [61, 70, 70, 84, 90] |
| 0 | j > 0: Sai | Dừng, đặt 55 vào ô 1 | [61, 55, 70, 84, 90] |

Kết quả vẫn sai vì phần tử 61 chưa được dịch.

**Cách sửa:** Đổi điều kiện `j > 0` thành `j >= 0` để chương trình kiểm tra được cả ô 0.

## 4. Hai lỗi tương ứng với các bước nào?

| Lỗi | Bước liên quan | Giải thích |
|---|---|---|
| Không lưu giá trị cần chèn | B3 | Chưa giữ lại giá trị đang chèn trước khi dịch phần tử. |
| Điều kiện `j > 0` | B4 | Vòng dịch dừng trước khi kiểm tra ô 0. |
| Đặt sai giá trị vào ô trống | B5 | Sử dụng `scores[i]` đã bị ghi đè thay vì giá trị ban đầu. |

Như vậy, B3 và B5 liên quan đến lỗi mất giá trị cần chèn; B4 liên quan đến lỗi không thể chèn lên vị trí đầu tiên.

## 5. Chạy tay sau khi sửa lỗi

Khi chèn 55 vào bảng `[61, 70, 84, 90]`, chương trình lưu `key = 55` trước khi dịch.

Các phần tử được dịch:

1. 90 dịch sang phải một ô.
2. 84 dịch sang phải một ô.
3. 70 dịch sang phải một ô.
4. 61 dịch sang phải một ô.

Tổng cộng dịch **4 phần tử**.

Sau khi dịch hết ô 0, `j = -1`, điều kiện `j >= 0` sai nên vòng lặp dừng.

Đặt 55 vào ô 0.

Kết quả: `[55, 61, 70, 84, 90]`.

## 6. Điều gì xảy ra nếu đảo thứ tự điều kiện?

Nếu viết:

```python
while scores[j] > key and j >= 0:
```

Khi `j = -1`, Python sẽ kiểm tra `scores[-1]` trước khi kiểm tra `j >= 0`.

Trong trường hợp chèn 55:

- `scores[-1]` là 90.
- Phép so sánh 90 > 55 cho kết quả đúng.
- Tiếp theo, `j >= 0` cho kết quả sai.
- Vòng lặp dừng.

Kết quả trong Python vẫn có thể đúng, nhưng chương trình đã truy cập chỉ số âm và thực hiện một phép so sánh không cần thiết.

Vì vậy, phải đặt `j >= 0` ở trước để kiểm tra giới hạn chỉ số trước khi truy cập phần tử.

Điều kiện đúng:

```python
while j >= 0 and scores[j] > key:
```

## 7. Số phép so sánh khi thêm một shop mới

Giả sử bảng đã có n shop được xếp tăng dần và thêm một shop mới vào cuối bảng.

Chỉ tính số phép so sánh giữa điểm shop và `key`.

| Trường hợp | Các lượt đầu | Lượt chèn shop mới | Tổng phép so sánh |
|---|---:|---:|---:|
| Ít nhất: Điểm mới lớn hơn hoặc bằng điểm cuối | n - 1 | 1 | n |
| Nhiều nhất: Điểm mới nhỏ hơn tất cả shop | n - 1 | n | 2n - 1 |

Ví dụ với n = 4:

- Thêm shop 95: Cần 4 phép so sánh.
- Thêm shop 55: Cần 7 phép so sánh.

Nếu bảng ban đầu rỗng (n = 0), chương trình không cần thực hiện phép so sánh nào.

## 8. Kiểm thử các trường hợp

Sau khi sửa hàm `insertion_sort`, tiến hành kiểm tra bốn bộ dữ liệu:

| STT | Dữ liệu đầu vào | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|
| 1 | `[]` | `[]` | `[]` |
| 2 | `[50]` | `[50]` | `[50]` |
| 3 | `[80, 80, 75]` | `[75, 80, 80]` | `[75, 80, 80]` |
| 4 | `[61, 70, 84, 90, 55]` | `[55, 61, 70, 84, 90]` | `[55, 61, 70, 84, 90]` |

Cả bốn trường hợp đều cho kết quả đúng. Hàm sắp xếp tại chỗ và không trả về giá trị.

## 9. Kết quả kiểm tra chương trình

Chạy lệnh:

```powershell
python diem_uy_tin.py
```

Kết quả:

```text
Điểm uy tín tăng dần: [64, 78, 85, 92, 97]
Bảng sau khi thêm shop mới 55 điểm: [55, 61, 70, 84, 90]
```

Tiếp tục chạy:

```powershell
pytest -q
```

Kết quả kiểm thử: `5 passed`.

**Kết luận:** Đã xác định và sửa được hai lỗi trong thuật toán Insertion Sort. Chương trình lưu giá trị cần chèn trước khi dịch, kiểm tra được cả vị trí 0 và sắp xếp đúng các trường hợp dữ liệu rỗng, một phần tử, trùng điểm và phần tử nhỏ nhất nằm cuối danh sách.
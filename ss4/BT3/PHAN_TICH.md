# PHÂN TÍCH VÀ SỬA LỖI MÃ MAY MẮN

## 1. Phân tích hàm reverse_code()

### a. Chạy thử code cũ với reverse_code("ABC")

Khi chạy hàm, chương trình gọi lần lượt:

- Lần 1: `reverse_code("ABC")` gọi tiếp `reverse_code("BC")`.
- Lần 2: `reverse_code("BC")` gọi tiếp `reverse_code("C")`.
- Lần 3: `reverse_code("C")` gọi tiếp `reverse_code("")`.
- Lần 4: `reverse_code("")` trả về chuỗi rỗng.

Khi các hàm trả kết quả:

```python
reverse_code("") = ""
reverse_code("C") = "C" + "" = "C"
reverse_code("BC") = "B" + "C" = "BC"
reverse_code("ABC") = "A" + "BC" = "ABC"
```

Kết quả vẫn là ABC vì code cũ ghép ký tự đầu tiên vào trước kết quả của lần gọi tiếp theo nên thứ tự không thay đổi.

Cách sửa là đưa kết quả đệ quy lên trước rồi mới ghép ký tự đầu tiên vào cuối:

```python
return reverse_code(code[1:]) + code[0]
```

### 2. Phân tích hàm is_symmetric()

### a. Chạy thử với mã "7887"

Các lần gọi hàm:

- Lần 1: `is_symmetric("7887")`, so sánh 7 và 7, giống nhau.
- Lần 2: `is_symmetric("88")`, so sánh 8 và 8, giống nhau.
- Lần 3: `is_symmetric("")`, chương trình truy cập `code[0]` nên bị lỗi.

Lỗi xảy ra ở lần gọi thứ 3 vì chuỗi đã rỗng nhưng chương trình vẫn lấy ký tự đầu và ký tự cuối. Chuỗi rỗng không có vị trí để truy cập nên xuất hiện lỗi IndexError.

### b. Vì sao mã "121" vẫn chạy đúng?

Khi kiểm tra mã 121:

- Lần 1: So sánh ký tự đầu là 1 và ký tự cuối là 1, hai ký tự giống nhau.
- Lần 2: Phần giữa còn lại là "2", chuỗi có một ký tự nên trả về True.

Mã 121 có độ dài lẻ nên sau khi bỏ hai ký tự ở hai đầu, chương trình còn một ký tự và gặp trường hợp cơ sở.

Thử thêm mã "123":

- So sánh 1 và 3, hai ký tự khác nhau.
- Hàm trả về False.

### 3. Sửa trường hợp cơ sở

Code cũ chỉ kiểm tra chuỗi có độ dài bằng 1. Vì vậy cần sửa thành:

```python
if len(code) <= 1:
    return True
```

Lý do: Chuỗi rỗng và chuỗi chỉ có một ký tự đều được xem là đối xứng.

Kiểm tra thêm:

| Mã | Kết quả |
|---|---|
| "" | True |
| "11" | True |
| "12" | False |

### 4. Kiểm tra ba câu hỏi của đệ quy

**Hàm reverse_code():**

- Trường hợp cơ sở: Nếu chuỗi rỗng thì trả về chuỗi rỗng.
- Ghép kết quả: Đảo phần còn lại trước rồi ghép ký tự đầu vào cuối.
- Tiến về cơ sở: Mỗi lần gọi bỏ đi một ký tự nên chuỗi sẽ ngắn dần đến khi rỗng.

**Hàm is_symmetric():**

- Trường hợp cơ sở: Nếu chuỗi có độ dài nhỏ hơn hoặc bằng 1 thì trả về True.
- Ghép kết quả: So sánh ký tự đầu và cuối. Nếu khác nhau trả về False, nếu giống nhau thì kiểm tra phần giữa.
- Tiến về cơ sở: Mỗi lần gọi bỏ đi hai ký tự nên chuỗi sẽ ngắn dần đến khi còn một ký tự hoặc rỗng.

### 5. Số lần gọi hàm đệ quy

**Hàm reverse_code():**

Mỗi lần gọi bỏ đi một ký tự, nên với chuỗi dài k ký tự sẽ có k + 1 lần gọi, tính cả lần gọi chuỗi rỗng.

**Hàm is_symmetric():**

Mỗi lần gọi bỏ đi hai ký tự.

- Nếu độ dài lẻ: Số lần gọi là (k + 1) / 2.
- Nếu độ dài chẵn: Số lần gọi là k / 2 + 1.

Ví dụ:

| Độ dài chuỗi | reverse_code | is_symmetric |
|---|---:|---:|
| 5 | 6 lần | 3 lần |
| 6 | 7 lần | 4 lần |
| 5000 | 5001 lần | 2501 lần |

Với chuỗi dài 5000 ký tự, hàm reverse_code có thể bị lỗi RecursionError vì số lần gọi vượt giới hạn đệ quy mặc định của Python. Hàm is_symmetric cũng có thể gặp lỗi này nếu chuỗi đủ dài và phải kiểm tra qua nhiều lần gọi.

### 6. Kiểm tra dữ liệu

| Trường hợp | Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| Đối xứng độ dài lẻ | "12321" | True | True |
| Đối xứng độ dài chẵn | "7887" | True | True |
| Không đối xứng, khác ở giữa | "12341" | False | False |
| Chuỗi rỗng | "" | True | True |

### 7. Kết luận

Sau khi sửa hai hàm, chương trình đã xử lý được cả chuỗi có độ dài chẵn, độ dài lẻ và chuỗi rỗng. Hàm đảo chuỗi cũng đã trả về đúng thứ tự ký tự. Như vậy, hai lỗi trong chương trình ban đầu đã được khắc phục.
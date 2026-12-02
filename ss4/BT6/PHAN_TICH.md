
# PHÂN TÍCH BÀI TẬP: TÌM GIAO DỊCH LỚN NHẤT

## 1. Yêu cầu bài toán

Viết hàm `largest(transactions)` để tìm giao dịch có số tiền lớn nhất trong danh sách.

Các yêu cầu:
- Nếu danh sách rỗng thì trả về `None`.
- Nếu danh sách có một phần tử thì trả về phần tử đó.
- Nếu có nhiều phần tử thì tìm số tiền lớn nhất bằng đệ quy.
- Không sử dụng hàm `max()` hoặc vòng lặp trong hàm.
- Không làm thay đổi danh sách ban đầu.

## 2. Phân tích code ban đầu

Code ban đầu:

```python
def largest(transactions):
    if len(transactions) == 1:
        return transactions[0]

    if transactions[0] > largest(transactions[1:]):
        return transactions[0]

    return largest(transactions[1:])
```

Sau khi đọc code, em nhận thấy có hai vấn đề:

**Lỗi 1: Chưa xử lý danh sách rỗng**

Điều kiện dừng chỉ kiểm tra danh sách có một phần tử. Nếu truyền danh sách rỗng vào, chương trình vẫn truy cập `transactions[0]`, dẫn đến lỗi `IndexError`.

Cách sửa: Bổ sung điều kiện nếu danh sách rỗng thì trả về `None`.

**Lỗi 2: Gọi đệ quy hai lần**

Trong trường hợp phần tử đầu tiên không lớn hơn kết quả của phần còn lại, chương trình gọi lại `largest(transactions[1:])` lần thứ hai.

Ví dụ với danh sách tăng dần `[1, 2, 3]`:

```text
largest([1, 2, 3])
    largest([2, 3])
        largest([3])
    largest([2, 3])
        largest([3])
```

Ta thấy cùng một danh sách bị xử lý lặp lại. Khi số lượng giao dịch tăng, số lần gọi hàm cũng tăng rất nhanh, làm chương trình chạy chậm.

## 3. Cách sửa

Em lưu kết quả của lần gọi đệ quy vào biến `remaining_largest`, sau đó sử dụng lại kết quả này để so sánh.

```python
def largest(transactions):
    if len(transactions) == 0:
        return None

    if len(transactions) == 1:
        return transactions[0]

    remaining_largest = largest(transactions[1:])

    if transactions[0] > remaining_largest:
        return transactions[0]

    return remaining_largest
```

## 4. Giải thích cách hoạt động

Ví dụ:

```python
largest([10000, 50000, 20000])
```

Quá trình xử lý:

- Lấy `10000` so sánh với kết quả lớn nhất của `[50000, 20000]`.
- Tiếp tục lấy `50000` so sánh với `20000`.
- Vì `50000` lớn hơn `20000`, hàm trả về `50000`.
- Quay lại lần gọi đầu tiên, so sánh `10000` với `50000`.
- Kết quả cuối cùng là `50000`.

Như vậy, mỗi lần gọi hàm chỉ xử lý một phần tử đầu tiên và gọi đệ quy một lần cho phần danh sách còn lại.

## 5. Kiểm tra các trường hợp

| Trường hợp | Danh sách | Kết quả |
|---|---|---|
| Danh sách rỗng | `[]` | `None` |
| Một giao dịch | `[75000]` | `75000` |
| Nhiều giao dịch | `[10000, 20000, 30000]` | `30000` |
| Có hai giá trị lớn nhất bằng nhau | `[10000, 50000, 20000, 50000]` | `50000` |

## 6. Đánh giá sau khi sửa

- Đã xử lý được danh sách rỗng.
- Đã tìm được giao dịch lớn nhất bằng đệ quy.
- Mỗi lần gọi chỉ thực hiện một lần gọi đệ quy tiếp theo.
- Không sử dụng `max()` hoặc vòng lặp trong hàm.
- Không làm thay đổi danh sách ban đầu.

Với danh sách có n phần tử, hàm có n lần gọi đệ quy. Tuy nhiên, do thao tác cắt danh sách `transactions[1:]` tạo danh sách mới ở mỗi lần gọi nên tổng thời gian thực hiện xét cả thao tác cắt là O(n²).


# PHÂN TÍCH LỖI: CHỌN CÁCH XẾP

## 1. Chạy tay count_out_of_order

Dữ liệu đầu vào:

[75, 99, 99, 129, 149]

Mã cũ sử dụng:

```python
for k in range(len(prices)):
    if prices[k] >= prices[k + 1]:
        count += 1
```

Bảng chạy tay:

| k | Cặp được so sánh | Kết quả |
|---|---|---|
| 0 | 75 và 99 | Sai (75 không lớn hơn 99) |
| 1 | 99 và 99 | Đúng theo điều kiện >= |
| 2 | 99 và 129 | Sai |
| 3 | 129 và 149 | Sai |
| 4 | 149 và prices[5] | IndexError |

Lỗi xảy ra tại k = 4 vì prices[5] nằm ngoài phạm vi list.

List có 5 phần tử chỉ có 4 cặp kề nhau, nên chỉ được duyệt từ k = 0 đến k = 3.

## 2. Lỗi với giá bằng nhau

Nếu chỉ sửa phạm vi vòng lặp thành:

```python
for k in range(len(prices) - 1):
```

Nhưng vẫn giữ điều kiện:

```python
if prices[k] >= prices[k + 1]:
```

Thì list [75, 99, 99, 129, 149] có 1 cặp lệch vì điều kiện >= coi hai giá trị bằng nhau là sai thứ tự.

Kết quả:
- Số cặp lệch: 1.
- Gợi ý: Gần xếp xong: Insertion sort.

Dòng gây lỗi là:

```python
if prices[k] >= prices[k + 1]:
```

Phải sửa thành:

```python
if prices[k] > prices[k + 1]:
```

Vì chỉ khi phần tử trước lớn hơn phần tử sau mới được tính là sai thứ tự. Hai giá trị bằng nhau vẫn được coi là đúng thứ tự.

## 3. Lỗi với list một phần tử

Với dữ liệu:

```python
prices = [120]
```

Ta có:
- bad = 0 vì không có cặp kề nhau.
- len(prices) - 1 = 1 - 1 = 0.

Điều kiện đầu tiên trong mã cũ:

```python
if bad == len(prices) - 1:
```

trở thành:

```python
if 0 == 0:
```

Do đó chương trình trả về:

"Xếp ngược: đảo list"

Đây là gợi ý sai vì list một phần tử đã được xếp.

Cách sửa: Đưa điều kiện bad == 0 lên trước điều kiện nhận diện list xếp ngược.

Như vậy:
- List rỗng: bad = 0, nhận gợi ý đã xếp.
- List một phần tử: bad = 0, nhận gợi ý đã xếp.
- List xếp ngược từ hai phần tử trở lên: bad = n - 1, nhận gợi ý đảo list.

Không cần thêm trường hợp riêng cho list một phần tử.

## 4. Danh sách lỗi và dữ liệu làm lộ

Có 3 lỗi chính:

| STT | Lỗi | Dòng gây lỗi | Dữ liệu nhỏ nhất làm lộ lỗi |
|---|---|---|---|
| 1 | Duyệt vượt phạm vi list | range(len(prices)) | [1] |
| 2 | Giá bằng nhau bị tính là sai thứ tự | >= | [1, 1] |
| 3 | List một phần tử bị nhận diện là xếp ngược | Thứ tự hai nhánh if | [120] |

Cả ba lỗi cần được sửa để chương trình đáp ứng đúng đặc tả.

## 5. List xếp ngược

Với list xếp ngược có n phần tử, tất cả các cặp kề nhau đều sai thứ tự.

Do đó số cặp lệch là:

n - 1

Ví dụ:

[459, 389, 259, 149, 99]

Có 5 phần tử và 4 cặp lệch.

Chỉ cần đảo list để nhận được:

[99, 149, 259, 389, 459]

Không cần chạy Bubble sort vì đảo list chỉ cần khoảng n/2 lần đổi chỗ.

Trong khi đó, Bubble sort ở trường hợp xấu nhất cần:

n(n - 1)/2 phép so sánh.

Với n = 1.000:

1.000 × 999 / 2 = 499.500 phép so sánh.

Vì vậy, đảo list hiệu quả hơn nhiều đối với dữ liệu xếp ngược hoàn toàn.

## 6. Chi phí đo trước

Hàm count_out_of_order phải kiểm tra tất cả các cặp kề nhau.

Với list có n phần tử, số phép so sánh là:

n - 1

Độ phức tạp thời gian:

O(n)

Insertion sort trên list gần xếp xong thường cần khoảng n phép so sánh, tức cũng có độ phức tạp O(n).

Vì vậy, việc đo trước không phải lúc nào cũng đáng thực hiện nếu mục tiêu chỉ là xếp một list gần như đã đúng thứ tự.

Lý do:
- Phải duyệt thêm một lượt để đếm cặp lệch.
- Chi phí đo trước cũng tuyến tính.
- Với list gần xếp xong, Insertion sort vốn đã rất nhanh.

Tuy nhiên, việc đo trước vẫn hữu ích khi cần phân loại dữ liệu để lựa chọn giữa giữ nguyên, đảo list, Insertion sort hoặc sorted().

## 7. Một cặp lệch nhưng vẫn tốn nhiều phép so sánh

Chọn list:

[2, 3, 4, 5, 6, 1]

Chỉ có một cặp kề nhau sai thứ tự:

6 > 1

Do đó count_out_of_order trả về 1.

Nhưng khi chạy Insertion sort:
- i = 1: 1 phép so sánh.
- i = 2: 1 phép so sánh.
- i = 3: 1 phép so sánh.
- i = 4: 1 phép so sánh.
- i = 5: 5 phép so sánh vì phần tử 1 phải đi qua toàn bộ 5 phần tử đứng trước.

Tổng số phép so sánh:

1 + 1 + 1 + 1 + 5 = 9.

Như vậy, dù chỉ có một cặp kề nhau sai thứ tự, Insertion sort vẫn phải thực hiện 9 phép so sánh với n = 6.

Điều này cho thấy số cặp lệch không phản ánh hoàn toàn số phép so sánh mà Insertion sort thực tế cần thực hiện.

## 8. Bộ dữ liệu thử

| STT | Dữ liệu đầu vào | Kết quả mong đợi | Kết quả thực tế sau sửa |
|---|---|---|---|
| 1 | [] | 0 - Đã xếp: không cần xếp | 0 - Đã xếp: không cần xếp |
| 2 | [120] | 0 - Đã xếp: không cần xếp | 0 - Đã xếp: không cần xếp |
| 3 | [99, 99] | 0 - Đã xếp: không cần xếp | 0 - Đã xếp: không cần xếp |
| 4 | [20, 10] | 1 - Xếp ngược: đảo list | 1 - Xếp ngược: đảo list |
| 5 | [75, 99, 99, 129, 149] | 0 - Đã xếp: không cần xếp | 0 - Đã xếp: không cần xếp |
| 6 | [259, 99, 389, 149, 459, 129] | 3 - Xáo trộn: sorted() | 3 - Xáo trộn: sorted() |

## KẾT LUẬN

Chương trình ban đầu có 3 lỗi chính:
1. Vòng lặp duyệt vượt phạm vi list.
2. Sử dụng >= khiến giá bằng nhau bị tính là sai thứ tự.
3. Thứ tự kiểm tra điều kiện khiến list một phần tử bị nhận diện nhầm là list xếp ngược.

Sau khi sửa:
- Hàm count_out_of_order đếm chính xác các cặp kề nhau sai thứ tự.
- Hàm choose_algorithm lựa chọn đúng thuật toán theo đặc điểm dữ liệu.
- Xử lý đúng list rỗng, list một phần tử và giá trị trùng nhau.
- Đáp ứng đầy đủ yêu cầu của đề bài.

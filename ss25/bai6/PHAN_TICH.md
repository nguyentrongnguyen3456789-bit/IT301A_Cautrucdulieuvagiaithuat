# Phân tích lỗi: công cụ thu nhỏ bộ dữ liệu sai

## 1. Chạy tay mã hiện tại

| k | data trước khi bỏ | smaller | fails(smaller) | data sau đó |
|---|---|---|---|---|
| 0 | [120, 85, 120, 60, 85, 300] | [85, 120, 60, 85, 300] | True | [85, 120, 60, 85, 300] |
| 1 | [85, 120, 60, 85, 300] | [85, 60, 85, 300] | True | [85, 60, 85, 300] |
| 2 | [85, 60, 85, 300] | [85, 60, 300] | False | [85, 60, 85, 300] |
| 3 | [85, 60, 85, 300] | [85, 60, 85] | True | [85, 60, 85] |
| 4 | [85, 60, 85] | [85, 60, 85] | True | [85, 60, 85] |
| 5 | [85, 60, 85] | [85, 60, 85] | True | [85, 60, 85] |

## 2. Phần tử bị bỏ sót

Sau k = 0, phần tử ở vị trí 0 của list mới (85) không bao giờ được thử bỏ, vì k chỉ tăng. Tương tự, sau k = 1, số 60 lùi về vị trí 1 nên cũng bị bỏ qua.

Lỗi này trái với bước B2: giữ bản ngắn hơn rồi phải quay lại B1 từ vị trí đầu.

## 3. Vì sao không báo lỗi chỉ số

Cắt lát (slicing) trong Python không báo lỗi khi chỉ số vượt quá độ dài. Với k = 4 và k = 5, `data[:k]` là cả list và `data[k + 1:]` là list rỗng. Do đó `smaller` bằng đúng `data`, không bỏ phần tử nào.

## 4. Chạy tay giải thuật đúng

| Lượt | Bỏ phần tử nào | Bộ còn lại |
|---|---|---|
| 1 | 120 (vị trí 0) | [85, 120, 60, 85, 300] |
| 2 | 120 (vị trí 1) | [85, 60, 85, 300] |
| 3 | 60 (vị trí 1) | [85, 85, 300] |
| 4 | 300 (vị trí 2) | [85, 85] |
| 5 | Không bỏ được phần tử nào, dừng | [85, 85] |

Cần 4 lần quay lại đầu (một lần sau mỗi lần bỏ thành công). `shrink` gọi `fails` tổng cộng 10 lần.

## 5. Bộ nhỏ nhất nói gì về lỗi của revenue_fast

`[85, 85]` cho thấy `revenue_fast` chỉ tính một lần các hóa đơn có cùng giá trị, do dùng `set(amounts)`. Kết quả là 85 thay vì 170.

Ca `[0, 40, 0]` cũng có giá trị trùng, nhưng giá trị trùng là 0. Mất một số 0 không làm tổng thay đổi: cả hai hàm đều trả 40.

## 6. Không sửa list của người gọi

Người gọi còn dùng bộ gốc, ví dụ để in báo cáo hoặc tái hiện lỗi. Nếu `shrink` sửa trực tiếp, bộ gốc sẽ mất.

Phép `data[:k] + data[k + 1:]` luôn tạo list mới. Lệnh `data = smaller` chỉ gán lại tên biến cục bộ, không đụng tới list ban đầu.

## 7. Số lần gọi fails

Trong `shrink`, nhiều nhất khoảng n(n + 1) / 2 lần, tức O(n²). Trường hợp xấu nhất là mỗi lượt chỉ bỏ được phần tử cuối: n + (n − 1) + ... + 1.

`shrink_report` gọi thêm một lần để kiểm tra bộ gốc.

## 8. Bộ dữ liệu thử

| Dữ liệu và điều kiện | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Bộ đã nhỏ nhất: `[85, 85]`, `fails` | [85, 85] | [85, 85] |
| Bộ không lộ lỗi: `[10, 20, 30]`, `fails` | [10, 20, 30] | [10, 20, 30] |
| List rỗng: `[]`, `fails` | [] | [] |
| `[9, 1, 1, 9]`, tổng từ 10 trở lên | [1, 9] | [1, 9] |
| `[1, 7, 2, 7, 3]`, có số 7 | [7] | [7] |

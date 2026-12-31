# Phân tích lỗi: công cụ đọc tỉ lệ khi n gấp đôi

## 1. Tính tay ratios của bảng quét tuần tự

| Dòng | Mã hiện tại (phép chia, kết quả) | Theo đặc tả (phép chia, kết quả) |
|---|---|---|
| 2.000 | 0.041 / 0.020 = 2.05 | 0.041 / 0.020 = 2.05 |
| 4.000 | 0.080 / 0.020 = 4.00 | 0.080 / 0.041 ≈ 1.95 |
| 8.000 | 0.163 / 0.020 = 8.15 | 0.163 / 0.080 ≈ 2.04 |

Dòng 4.000 và 8.000 chia sai. Dòng 2.000 đúng vì dòng ngay trước nó cũng là dòng đầu.

## 2. Vì sao tỉ lệ tăng dần 2, 4, 8

Mã hiện tại luôn chia cho `rows[0][1]`, tức thời gian ở n = 1.000. Ba tỉ lệ thật ra so n = 2.000, 4.000, 8.000 với n = 1.000, nghĩa là kích thước gấp 2, 4, 8 lần. Với hàm O(n), thời gian tăng theo kích thước nên tỉ lệ cũng xấp xỉ 2, 4, 8.

Sửa: chia cho `rows[k - 1][1]`.

## 3. Lỗi thứ tự hai ngưỡng trong guess

Với `guess(1.0)`, câu lệnh `if ratio < 3` được xét trước. Vì 1.0 < 3 nên hàm trả ngay "O(n) hoặc O(n log n)".

Mọi số nhỏ hơn 1.5 cũng nhỏ hơn 3, nên đã bị `return` ở nhánh đầu. Do đó nhánh `ratio < 1.5` không bao giờ chạy tới.

Sửa: xét ngưỡng hẹp (`< 1.5`) trước, rồi mới đến `< 3`.

## 4. Bảng một dòng

`range(1, 1)` rỗng nên `ratios` trả `[]`. Lỗi `IndexError` phát sinh ở biểu thức `values[-1]` trong `verdict`, vì list rỗng không có phần tử cuối.

Sau khi sửa, `verdict` trả "chưa đủ số đo (cần ít nhất 2 kích thước)".

## 5. Bảng so từng cặp

Kết luận không đổi, vẫn là O(n²).

- Mã hiện tại: tỉ lệ cuối là 128.97 / 1.95 ≈ 66.1.
- Sau khi sửa: tỉ lệ cuối là 128.97 / 32.06 ≈ 4.0.

Cả hai đều từ 3 trở lên nên rơi vào cùng nhánh O(n²). Vì vậy lỗi của `ratios` chỉ lộ ở các con số tỉ lệ (16.4, 66.1), không lộ ở kết luận.

## 6. Vì sao nhận định theo tỉ lệ cuối

Tỉ lệ cuối ứng với kích thước lớn nhất. Ở đó chi phí cố định và nhiễu đo chiếm phần nhỏ hơn, nên tỉ lệ phản ánh tốc độ tăng tốt hơn.

Ví dụ: `[(1000, 1.0), (2000, 4.4), (4000, 8.6)]` cho tỉ lệ `[4.4, 2.0]`. Tỉ lệ đầu cho kết luận O(n²), tỉ lệ cuối cho O(n) hoặc O(n log n).

## 7. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Bảng rỗng `[]` | chưa đủ số đo (cần ít nhất 2 kích thước) | chưa đủ số đo (cần ít nhất 2 kích thước) |
| Bảng một dòng `[(1000, 0.5)]` | chưa đủ số đo (cần ít nhất 2 kích thước) | chưa đủ số đo (cần ít nhất 2 kích thước) |
| Tỉ lệ bằng 1.5: `[(1000, 2), (2000, 3)]` | tỉ lệ [1.5] → O(n) hoặc O(n log n) | tỉ lệ [1.5] → O(n) hoặc O(n log n) |
| Tỉ lệ bằng 3.0: `[(1000, 2), (2000, 6)]` | tỉ lệ [3.0] → O(n²) | tỉ lệ [3.0] → O(n²) |
| Tỉ lệ nhỏ hơn 1: `[(1000, 2), (2000, 1)]` | tỉ lệ [0.5] → O(1) hoặc O(log n) | tỉ lệ [0.5] → O(1) hoặc O(log n) |

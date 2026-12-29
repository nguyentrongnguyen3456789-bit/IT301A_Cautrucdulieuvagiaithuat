# Phân tích lỗi: đối soát hai khoản đặt cọc

Sổ dùng khi chạy tay: `[900, 350, 1250, 600, 350, 800]`

## 1. Chạy tay mã hiện tại (khoản chuyển 700)

| j | amounts[j] | seen lúc tra | need | Có trong seen? |
|---|---|---|---|---|
| 0 | 900 | [900] | -200 | không |
| 1 | 350 | [900, 350] | 350 | có, trả (1, 1), đã xét 2 khoản |

Ở j = 1, số 350 tìm được trong `seen` chính là khoản đang xét.

## 2. Lỗi ghép một đơn với chính nó

- **Dòng lỗi:** `seen.append(amounts[j])` đứng trước `if need in seen:`.
- **Trái với giải thuật:** B4 (tra) phải làm trước B5 (ghi). Mã cũ ghi trước, tra sau, nên khi `need == amounts[j]` thì đơn j khớp với chính nó.
- **Vì sao 1500 và 1600 không lộ lỗi:** ở mọi vòng đã chạy, `need` đều khác `amounts[j]` (không khoản nào bằng đúng một nửa khoản chuyển), nên việc ghi sớm không ảnh hưởng.

## 3. Vì sao một vòng lặp mà vẫn O(n²)

`need in seen` và `seen.index(need)` trên list phải dò từng phần tử, tức là có một vòng lặp ẩn bên trong vòng `for`.

Mã cũ ghi trước khi tra, nên ở vòng j list có j + 1 phần tử. Với 60.000 đơn không khớp, số phép so là:

1 + 2 + ... + 60.000 = 60.000 × 60.001 / 2 = **1.800.030.000** (khoảng 1,8 tỷ).

Chạy thử trên máy kiểm tra, mã cũ mất khoảng 8,5 giây, vượt giới hạn 2 giây. Mã mới mất khoảng 0,01 giây.

## 4. Ghi gì vào từ điển

Phải ghi `seen[amounts[j]] = j` vì hàm cần trả **vị trí gốc** của đơn kia để kế toán đánh dấu đã thu. Nếu chỉ ghi số tiền thì biết là có đơn khớp nhưng không biết đơn nào, muốn biết phải dò lại sổ.

## 5. Chạy tay sau khi sửa (khoản chuyển 700)

| j | amounts[j] | seen lúc tra (số tiền: vị trí) | need | Kết quả |
|---|---|---|---|---|
| 0 | 900 | {} | -200 | không có, ghi 900: 0 |
| 1 | 350 | {900: 0} | 350 | không có, ghi 350: 1 |
| 2 | 1250 | {900: 0, 350: 1} | -550 | không có, ghi 1250: 2 |
| 3 | 600 | {900: 0, 350: 1, 1250: 2} | 100 | không có, ghi 600: 3 |
| 4 | 350 | {900: 0, 350: 1, 1250: 2, 600: 3} | 350 | có |

Hàm dừng ở **j = 4**, trả `((1, 4), 5)`.

## 6. Sổ có nhiều đơn cùng số tiền

- Khi j = 4, lúc tra `seen[350] = 1`. Đơn ở vị trí 4 chưa được ghi.
- Ba đơn 350 với khoản chuyển 700: hàm trả cặp gồm **đơn 350 thứ nhất và thứ hai**, rồi dừng, không xét tới đơn thứ ba. Ví dụ `[350, 350, 350]` cho `((0, 1), 2)`.
- Nếu khoản chuyển cần 350 cộng với một số tiền khác xuất hiện sau cả ba đơn, từ điển giữ vị trí của đơn 350 ghi **gần nhất** vì giá trị cũ bị ghi đè.

## 7. Độ phức tạp, so với hai con trỏ

- Thời gian **O(n)** (mỗi lần tra từ điển trung bình O(1)), bộ nhớ phụ **O(n)**.
- Hai con trỏ cần sổ đã xếp. Xếp lại `amounts` làm mất vị trí gốc và trái yêu cầu đề. Nếu xếp một bản sao gồm các cặp (số tiền, vị trí) thì giữ được vị trí, nhưng tốn O(n log n) thời gian và vẫn tốn O(n) bộ nhớ, lại không cho ra "số khoản đã xét" theo thứ tự ghi sổ như đặc tả.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Sổ rỗng: `[]`, 1500 | `(None, 0)` | `(None, 0)` |
| Một đơn: `[900]`, 1800 | `(None, 1)` | `(None, 1)` |
| Hai đơn cùng số tiền: `[350, 350]`, 700 | `((0, 1), 2)` | `((0, 1), 2)` |
| Bằng hai lần một đơn duy nhất: sổ 6 đơn, 1800 | `(None, 6)` | `(None, 6)` |
| Không có cặp: sổ 6 đơn, 5000 | `(None, 6)` | `(None, 6)` |

# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

Ký hiệu: `n` là số giờ (dữ liệu mẫu n = 24). Khung bắt đầu ở giờ s gồm các giờ s đến s + k - 1.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến từng giờ | Không nhập | `<giờ>h: <số> chuyến`, cuối cùng `Có <n> giờ` | Không có |
| 2. Khung đông nhất | `k` (chuỗi, đổi sang int) | `Đông nhất: <khung>, <tổng> chuyến` | `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` (0, 25, chữ); nhiều khung bằng nhau thì chọn khung sớm nhất |
| 3. Khung vắng nhất | `k` | `Vắng nhất: <khung>, <tổng> chuyến` | Giống chức năng 2 |
| 4. Trung bình trượt | `k` | `Trung bình trượt <k> giờ (<m> khung): <các giá trị>` (1 chữ số thập phân) | Lỗi số giờ giống chức năng 2; k = n chỉ có 1 khung |
| 5. Thoát | Không nhập | `Tạm biệt!` | Không có |
| Chọn menu | Chuỗi | Chạy chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm nghiệp vụ khi nhận k không hợp lệ: `window_sums` và `moving_average` trả `[]`, `busiest` và `quietest` trả `None`. Không chức năng nào sửa list `trips`.

## 2. Luồng chương trình

```
trips <- make_trips()
lặp:
    in menu, đọc lựa chọn
    nếu 1: in từng giờ, in số giờ
    nếu 2, 3, 4:
        đọc k, kiểm tra 1..n
        2: tìm khung có tổng lớn nhất, in
        3: tìm khung có tổng nhỏ nhất, in
        4: chia mọi tổng cho k, làm tròn, in
    nếu 5: in "Tạm biệt!", thoát
    khác: báo lựa chọn không hợp lệ
    nếu k sai: in "Lỗi: <thông báo>", quay lại menu
```

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

- **B1.** `n <- số phần tử của trips`.
- **B2.** Nếu `k < 1` hoặc `k > n`: trả `[]`.
- **B3.** `tong <- trips[0] + ... + trips[k-1]` (khung đầu tiên).
- **B4.** `ket_qua <- [tong]`, `gio <- k`.
- **B5.** Nếu `gio = n`: trả `ket_qua`.
- **B6.** `tong <- tong + trips[gio] - trips[gio - k]`.
- **B7.** Thêm `tong` vào `ket_qua`, tăng `gio` thêm 1, quay lại B5.

```mermaid
flowchart TD
    A([Bắt đầu: trips, k]) --> B[n = số phần tử của trips]
    B --> C{k < 1 hoặc k > n?}
    C -- Đúng --> D([Trả list rỗng])
    C -- Sai --> E[tong = tổng k giờ đầu]
    E --> F[ket_qua = list chứa tong; gio = k]
    F --> G{gio < n?}
    G -- Sai --> H([Trả ket_qua])
    G -- Đúng --> I["tong = tong + trips[gio] - trips[gio - k]"]
    I --> J[Thêm tong vào ket_qua; gio = gio + 1]
    J --> G
```

Chạy tay k = 3, năm khung đầu (giờ 0 đến 6 có số chuyến 40, 25, 15, 10, 20, 60, 180):

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| 0h-2h | 0h, 1h, 2h (40 + 25 + 15) | - | 80 |
| 1h-3h | 3h (+10) | 0h (-40) | 50 |
| 2h-4h | 4h (+20) | 1h (-25) | 45 |
| 3h-5h | 5h (+60) | 2h (-15) | 90 |
| 4h-6h | 6h (+180) | 3h (-10) | 260 |

## 4. Số khung; dấu so sánh trong busiest

**Số khung:** giờ bắt đầu s phải thoả `s >= 0` và `s + k - 1 <= n - 1`, tức `0 <= s <= n - k`. Vậy có `n - k + 1` khung (với 1 <= k <= n). Ví dụ n = 24: k = 1 có 24 khung, k = 24 có 1 khung.

**k > n:** khung cần nhiều giờ hơn dữ liệu đang có. Khi đó `n - k < 0`, không có giờ bắt đầu s nào thoả, nên không có khung nào.

**Dấu so sánh:** dùng `>`. Khung đang giữ chỉ bị thay khi khung mới **lớn hơn hẳn**.

Ví dụ k = 1: giờ 8 và giờ 18 cùng có 510 chuyến. Duyệt đến giờ 8, khung tốt nhất là giờ 8. Đến giờ 18, `510 > 510` sai nên vẫn giữ giờ 8, kết quả `8h-8h`. Nếu dùng `>=` thì `510 >= 510` đúng, giờ 18 sẽ thay giờ 8 (lỗi của bản cũ). Tương tự, `quietest` dùng `<`.

## 5. Số phép cộng và Big-O

n = 300.000, k = 100.000, số khung là n - k + 1 = 200.001.

| | Bản cũ | Bản mới |
|---|---|---|
| Cách tính | Mỗi khung cộng lại k số | Cộng khung đầu, sau đó mỗi bước thêm một, bỏ một |
| Số phép tính | 200.001 × 100.000 = 20.000.100.000 (khoảng 2 × 10^10) | 100.000 + 2 × 200.000 = 500.000 phép cộng, trừ |
| Big-O thời gian | O((n - k + 1) × k), xấu nhất O(n²) | O(n) |

`busiest` và `quietest` duyệt thêm một lượt các tổng nên vẫn là O(n). Bản mới dùng thêm O(n - k + 1) bộ nhớ để lưu các tổng.

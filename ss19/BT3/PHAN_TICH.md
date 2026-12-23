# Phân tích lỗi: báo cáo số phép so sánh

## 1. Chạy tay merge_dem hiện tại

Chạy tay `merge_dem([10, 14, 29], [13, 37])` trên mã hiện tại (`i = 0`, `j = 0`, `dem = 0`):

| Vòng | Cặp so sánh | Nhánh | dem sau vòng |
|---|---|---|---|
| 1 | `left[0] = 10` với `right[0] = 13` (`10 <= 13` là `True`) | `if` | `1` |
| 2 | `left[1] = 14` với `right[0] = 13` (`14 <= 13` là `False`) | `else` | `1` *(bỏ sót!)* |
| 3 | `left[1] = 14` với `right[1] = 37` (`14 <= 37` là `True`) | `if` | `2` |
| 4 | `left[2] = 29` với `right[1] = 37` (`29 <= 37` là `True`) | `if` | `3` |

Sau vòng 4, `i = 3 == len(left)` nên dừng vòng `while`; phần còn lại `right[1:] = [37]` được nối đuôi mà không so sánh gì.

- **Hàm hiện tại trả về:** `([10, 13, 14, 29, 37], 3)` (`3` phép so sánh).
- **Số phép so sánh thực tế:** `4` phép (thiếu phép so sánh `14` với `13` ở vòng 2).

## 2. Lỗi đặt bộ đếm

- **Dòng làm số đếm thiếu:** dòng `dem += 1` (dòng 9 trong mã gốc) đang nằm bên trong nhánh `if left[i] <= right[j]:`.
- **Phép so sánh bị bỏ sót:** mọi phép so sánh cho kết quả `left[i] > right[j]` (chương trình đi vào nhánh `else` để lấy `right[j]`). Dù đã thực hiện phép so sánh giữa hai phần tử dữ liệu, `dem` không được cộng thêm `1`.
- **Cách sửa chỉ cần một dòng:** chuyển `dem += 1` lên **ngay trước** câu lệnh `if left[i] <= right[j]:` (vẫn nằm trong vòng `while`). Khi đó cả hai nhánh `if` và `else` đều được đếm đúng 1 phép so sánh mỗi vòng.

```python
while i < len(left) and j < len(right):
    dem += 1
    if left[i] <= right[j]:
        ...
    else:
        ...
```

## 3. Cây chia 5 chuyến và các lần trộn bị bỏ sót

Dữ liệu: `prices = [290, 250, 310, 250, 275]`, chia theo `mid = len(a) // 2`:

```text
                [290, 250, 310, 250, 275]
                trộn [250, 290] + [250, 275, 310]: 4 phép so sánh
               /                                 \
      [290, 250]                               [310, 250, 275]   [X không cộng dem_right]
      trộn [290] + [250]: 1 phép               trộn [310] + [250, 275]: 2 phép   [X]
       /         \                              /            \
    [290]       [250]                        [310]       [250, 275]   [X]
     (0)         (0)                          (0)        trộn [250] + [275]: 1 phép   [X]
                                                          /         \
                                                       [250]       [275]
                                                        (0)         (0)
```

Chi tiết từng lần trộn:
1. Trộn `[290]` với `[250]` → `[250, 290]`: so `290` với `250` (`else`) → **1 phép** *(mã cũ đếm `0` vì thiếu nhánh `else`)*.
2. Trộn `[250]` với `[275]` → `[250, 275]`: so `250` với `275` (`if`) → **1 phép** *(đánh dấu `[X]`: bị bỏ khỏi tổng vì không cộng `dem_right`)*.
3. Trộn `[310]` với `[250, 275]` → `[250, 275, 310]`: so `310` với `250` (`else`), `310` với `275` (`else`) → **2 phép** *(đánh dấu `[X]`: mã cũ vừa đếm `0` vừa bỏ khỏi tổng gốc)*.
4. Trộn `[250, 290]` với `[250, 275, 310]` → `[250, 250, 275, 290, 310]`: so `250<=250` (`if`), `290>250` (`else`), `290>275` (`else`), `290<=310` (`if`) → **4 phép** *(mã cũ chỉ đếm `2` nhánh `if`)*.

Các lần trộn mã hiện tại **không cộng vào tổng** (toàn bộ nửa phải của nút gốc):
- `[X]` Trộn `[250]` với `[275]` (`1` phép).
- `[X]` Trộn `[310]` với `[250, 275]` (`2` phép).

## 4. Lỗi cộng số đếm

- **Dòng làm `merge_sort_dem` bỏ sót:** dòng `return merged, dem_left + dem_merge` (dòng 28 trong mã gốc) đã bỏ sót `dem_right`.
- **Những lần trộn còn được cộng:** khi bỏ số của mọi nửa phải, chỉ còn các lần trộn nằm trên **nhánh ngoài cùng bên trái** (từ gốc đi liên tục sang con trái với kích thước `n, n/2, n/4, ..., 2`).
- **Vì sao tổng chỉ cỡ `n` và tỉ lệ gấp ~`2.01`:**
  - Nếu chỉ mắc lỗi thiếu `dem_right`, tổng dọc nhánh trái xấp xỉ cấp số nhân:
    $$n + \frac{n}{2} + \frac{n}{4} + \frac{n}{8} + \dots \approx 2n$$
    Kiểm chứng thực tế khi chỉ thiếu `dem_right`: `n = 1000 → 1976`, `n = 2000 → 3975`, `n = 4000 → 7973` (tổng kích thước nhánh trái của `4000` là `4000 + 2000 + 1000 + 500 + 250 + 125 + 62 + 31 + 15 + 7 + 3 = 7993`).
  - Cộng thêm lỗi 1 (`merge_dem` không đếm nhánh `else`), mỗi lần trộn trên nhánh trái chỉ còn đếm xấp xỉ một nửa, khiến tổng giảm từ $\approx 2n$ xuống còn $\approx n$ (`988`, `1987`, `3987`).
  - Vì tổng tăng tuyến tính $O(n)$ theo `n`, khi `n` gấp đôi thì tỉ lệ chỉ khoảng `2.01` thay vì `~2.2`.

## 5. Số đếm sau khi sửa

Sau khi sửa cả hai lỗi, `merge_sort_dem([290, 250, 310, 250, 275])` trả về `([250, 250, 275, 290, 310], 8)`.

Đối chiếu với cây chia ở mục 3:
- `1` (`[290]` + `[250]`) + `1` (`[250]` + `[275]`) + `2` (`[310]` + `[250, 275]`) + `4` (`[250, 290]` + `[250, 275, 310]`) = **8**.

## 6. Trần số tầng × n

Với `n = 4.000`:
- Số lần chia đôi `4.000` tới `1` (theo nhánh lớn nhất của cây đệ quy thực tế):
  `4000 → 2000 → 1000 → 500 → 250 → 125 → 63 → 32 → 16 → 8 → 4 → 2 → 1` → **12 tầng** (khớp $\lceil \log_2 4000 \rceil = 12$, vì $\log_2 4000 \approx 11{,}97$).
- **Trần `số tầng × n`:** `12 × 4.000 = 48.000`.
- **Số đếm thật (sau khi sửa):** `42.768`.
- **Nằm dưới trần:** `48.000 - 42.768 = 5.232` phép so sánh (khoảng `10,9%`).

*(Lưu ý: nếu chia nguyên `// 2` theo nhánh nhỏ hơn thì có 11 bước `4000 → ... → 3 → 1`, tương ứng `11 × 4.000 = 44.000`, vẫn cao hơn `42.768` là `1.232`; độ sâu thực tế của cây chia là 12 tầng.)*

## 7. Vì sao không tính phần nối đuôi

- **Lý do không tính:** Khi vòng `while` kết thúc, ít nhất một trong hai list `left`, `right` đã hết phần tử. Các phần tử còn lại ở list kia đã có thứ tự sẵn và đều lớn hơn (hoặc bằng) mọi phần tử đã đưa vào `result`, nên `result.extend(left[i:])` và `result.extend(right[j:])` chỉ chép thẳng sang list kết quả mà **không thực hiện bất kỳ phép so sánh hai phần tử dữ liệu nào**.
- **Nếu tính cả phần nối đuôi trên 5 chuyến `[290, 250, 310, 250, 275]`:**
  - `merge([290], [250])`: nối `[290]` (`+1`)
  - `merge([250], [275])`: nối `[275]` (`+1`)
  - `merge([310], [250, 275])`: nối `[310]` (`+1`)
  - `merge([250, 290], [250, 275, 310])`: nối `[310]` (`+1`)
  - Tổng cộng thêm `4` phần tử nối đuôi, số đếm sẽ thành `8 + 4 = 12`.

## 8. Bộ dữ liệu thử

| Dữ liệu | Số đếm mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Một bên rỗng: `merge_dem([], [10, 20, 30])` | `0` | `([10, 20, 30], 0)` |
| Bên trái hết trước: `merge_dem([10, 20], [30, 40, 50])` | `2` | `([10, 20, 30, 40, 50], 2)` |
| Bên phải hết trước: `merge_dem([30, 40, 50], [10, 20])` | `2` | `([10, 20, 30, 40, 50], 2)` |
| Có phần tử bằng nhau: `merge_dem([250, 290], [250, 275, 310])` | `4` | `([250, 250, 275, 290, 310], 4)` |
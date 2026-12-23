# Phân tích lỗi: gộp lịch nhiều bến

## 1. Chạy tay mã hiện tại với ba bến

Với `schedules = [mien_dong, mien_tay, an_suong]` (`len(schedules) = 3`):
- Trước vòng lặp: `result = schedules[0] = ['05:30', '09:15', '22:00']` (`mien_dong`).
- `range(1, len(schedules) - 1)` là `range(1, 2)` → chỉ chạy với `k = 1`.

| k | Hai list đem trộn | result sau vòng |
|---|---|---|
| 1 | `result = ['05:30', '09:15', '22:00']` và `schedules[1] = ['06:00', '13:00']` | `['05:30', '06:00', '09:15', '13:00', '22:00']` |

- **Bến không bao giờ được trộn:** bến cuối cùng `schedules[2]` (`an_suong = ['07:00', '10:30', '23:00']`).
- **Vì sao:** `range(1, len(schedules) - 1)` dừng ở chỉ số `len(schedules) - 2`, nên phần tử cuối cùng (chỉ số `len(schedules) - 1`) luôn bị bỏ qua.

## 2. Các giá trị k theo số bến

Với `range(1, len(schedules) - 1)`:

| Số bến `len(schedules)` | Biểu thức `range` | Các giá trị `k` | Ghi chú |
| :---: | :--- | :--- | :--- |
| `1` | `range(1, 0)` | *(rỗng, không chạy vòng nào)* | Trả thẳng `schedules[0]` (alias) |
| `2` | `range(1, 1)` | *(rỗng, không chạy vòng nào)* | Bỏ mất bến cuối `schedules[1]` và trả thẳng alias `schedules[0]` |
| `3` | `range(1, 2)` | `1` | Bỏ mất bến cuối `schedules[2]` |
| `4` | `range(1, 3)` | `1, 2` | Bỏ mất bến cuối `schedules[3]` |

## 3. Lỗi làm đổi lịch gốc

- Khi **chỉ có 1 bến**, `result = schedules[0]` không tạo bản sao mà làm cho `result` và `only` **cùng trỏ tới một list**. Sau đó `range(1, 0)` rỗng nên vòng `for` không chạy và hàm trả về chính `only`. Khi bảng điện tử gọi `board.append("21:00")`, list gốc `only` cũng bị thay đổi theo thành `['08:00', '20:00', '21:00']`.
- Khi **có từ 3 bến trở lên** (trong mã gốc), vòng `for` chạy ít nhất 1 lần và gọi `result = merge(result, schedules[k])`. Vì `merge` luôn tạo và trả về một **list mới**, `result` không còn trỏ tới `schedules[0]` nữa nên thao tác `append` trên list trả về không ảnh hưởng đến lịch gốc. *(Lưu ý: riêng trường hợp **2 bến** ở mã gốc, `range(1, 1)` cũng rỗng nên thực tế vẫn trả về alias của `schedules[0]`!)*

## 4. Lỗi ngày nghỉ lễ và giá trị khởi đầu đúng

- **Dòng gây `IndexError`:** dòng `result = schedules[0]` (dòng 20 trong mã gốc). Khi `schedules = []`, chỉ số `0` không tồn tại nên Python ném `IndexError: list index out of range`.
- **Giá trị khởi đầu để cả ba lỗi cùng biến mất:** khởi tạo `result = []` và duyệt **toàn bộ** `schedules`:

```python
result = []
for schedule in schedules:
    result = merge(result, schedule)
return result
```

- **Giải thích:**
  1. `schedules == []`: không truy cập `schedules[0]`, vòng lặp không chạy và trả về `[]` mới → hết `IndexError`.
  2. `schedules == [only]`: gọi `merge([], only)` → `merge` luôn tạo list mới nên `board.append("21:00")` không làm đổi `only`.
  3. `schedules` có nhiều bến: duyệt hết từ phần tử đầu đến phần tử cuối (không dùng `len(schedules) - 1`) nên không bến nào bị bỏ sót.

## 5. Các lần gọi merge sau khi sửa

Với `mien_dong = ['05:30', '09:15', '22:00']`, `mien_tay = ['06:00', '13:00']`, `an_suong = ['07:00', '10:30', '23:00']`:

1. `merge([], ['05:30', '09:15', '22:00'])` → `['05:30', '09:15', '22:00']` — **0 phép so sánh** (một bên rỗng, vòng `while` không chạy).
2. `merge(['05:30', '09:15', '22:00'], ['06:00', '13:00'])` → `['05:30', '06:00', '09:15', '13:00', '22:00']` — **4 phép so sánh** (`05:30<=06:00`, `09:15>06:00`, `09:15<=13:00`, `22:00>13:00`; nối đuôi `['22:00']`).
3. `merge(['05:30', '06:00', '09:15', '13:00', '22:00'], ['07:00', '10:30', '23:00'])` → `['05:30', '06:00', '07:00', '09:15', '10:30', '13:00', '22:00', '23:00']` — **7 phép so sánh** (`05:30<=07:00`, `06:00<=07:00`, `09:15>07:00`, `09:15<=10:30`, `13:00>10:30`, `13:00<=23:00`, `22:00<=23:00`; nối đuôi `['23:00']`).

**Tổng cộng:** `0 + 4 + 7 = 11` phép so sánh.

## 6. Số phép so sánh của trộn lần lượt

Với `k` bến (`k >= 1`), mỗi bến `m` chuyến (`m >= 1`), hai list độ dài `a` và `b` khác rỗng tốn tối đa `a + b - 1` phép so sánh:
- Lần 1: `merge([], s_1)` → `0` phép.
- Lần 2: `merge(m, m)` → tối đa `2m - 1`.
- Lần 3: `merge(2m, m)` → tối đa `3m - 1`.
- ...
- Lần `k`: `merge((k-1)m, m)` → tối đa `km - 1`.

**Công thức tổng quát (trường hợp xấu nhất):**
$$\sum_{j=2}^{k} (jm - 1) = (k - 1)\left(\frac{m(k + 2)}{2} - 1\right) = O(k^2 m)$$

Tính cụ thể:
- Với **`k = 3, m = 50`**: `(99 + 149) = 248` phép so sánh (theo công thức: `2 × (50 × 5 / 2 - 1) = 2 × 124 = 248`).
- Với **`k = 30, m = 50`**: `29 × (50 × 32 / 2 - 1) = 29 × 799 = 23.171` phép so sánh.

## 7. So với nối rồi Merge sort

Đặt tổng số chuyến $N = k \cdot m$:
- Nối mọi list thành một list chung: $O(N) = O(km)$.
- Chạy Merge sort trên $N$ chuyến: $O(N \log N) = O(km \log(km))$.
- So với trộn lần lượt $O(k^2 m) = O(N \cdot k)$:
  - Khi **`k` nhỏ** (ví dụ `k = 3, m = 50`), trộn lần lượt chỉ tốn tối đa `248` phép so sánh, ít hơn nhiều so với $150 \log_2 150 \approx 1.084$ của Merge sort.
  - Khi **`k` lớn** (cỡ $k$ lớn hơn $\log_2(km)$, ví dụ ngay tại `k = 30, m = 50` thì trộn lần lượt đã lên tới `23.171` trong khi $1500 \log_2 1500 \approx 15.826$), **nối rồi gọi Merge sort tốt hơn rõ rệt** vì tránh được hệ số $k^2$.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Không bến: `merge_all([])` | `[]` | `[]` |
| Một bến: `merge_all([['08:00', '20:00']])` | `['08:00', '20:00']` *(list mới)* | `['08:00', '20:00']` *(list mới, không đổi bản gốc)* |
| Hai bến: `merge_all([['06:00', '10:00'], ['05:30', '09:00']])` | `['05:30', '06:00', '09:00', '10:00']` | `['05:30', '06:00', '09:00', '10:00']` |
| Có bến rỗng ở giữa: `merge_all([['05:30', '09:15'], [], ['07:00', '10:30']])` | `['05:30', '07:00', '09:15', '10:30']` | `['05:30', '07:00', '09:15', '10:30']` |
# Phân tích và thiết kế: VnExpress Back Forward CLI

## 1. Dữ liệu

- `current`: mã bài đang đọc (bắt đầu `A100`).
- `back`: `deque(maxlen=5)`, bài gần nhất ở **cuối**. Đủ 5 bài mà `append` thì bài cũ nhất (đầu) tự rơi ra.
- `forward`: list dùng như ngăn xếp, đỉnh ở **cuối** (`append`, `pop`).

## 2. Input / Output từng chức năng

| Chức năng | Input | Output thường | Trường hợp đặc biệt (bẫy) |
|---|---|---|---|
| 1. Xem bài đang đọc | không | `Đang đọc: <mã>` | không đổi dữ liệu |
| 2. Mở bài | mã bài (gõ thường, thừa khoảng trắng đều được) | `Đang đọc: <MÃ>`; `current` vào `back`, `forward` bị xóa sạch (Bẫy 1); `back` đầy thì bài cũ nhất rơi (Bẫy 2) | sai dạng: `Lỗi: Mã bài phải có dạng A và 3 chữ số`; trùng bài đang đọc: `Lỗi: Bạn đang đọc bài <mã>`; lỗi thì dữ liệu giữ nguyên |
| 3. Quay lại | không | `current` vào `forward`, lấy bài cuối `back`; `Đang đọc: <mã>` | `back` rỗng: `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | không | `current` vào `back`, lấy đỉnh `forward`; `Đang đọc: <mã>` | `forward` rỗng: `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | 1 (quay lại) hoặc 2 (tiến tới) | danh sách, bài sẽ tới trước đứng trước, cách nhau `, `; rỗng thì `(trống)`; không đổi `back`, `forward` (Bẫy 4) | menu phụ sai: `Lựa chọn không hợp lệ.` rồi về menu chính |
| 6. Thoát | không | `Cảm ơn bạn đã đọc VnExpress!` | |
| khác | | | menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Thứ tự (Bẫy 3): Quay lại lấy bài gần nhất trước, nên `history("back")` là `back` đảo ngược; Tiến tới lấy bài vừa rời đi trước, nên `history("forward")` là `forward` đảo ngược.

## 3. Luồng chương trình

```
reader = Reader()
lặp:
    in menu; đọc lựa chọn
    1 -> in current
    2 -> đọc mã; visit(): check_code (sai -> ValueError)
                       nếu trùng current -> ValueError
                       back.append(current); current = mã; forward.clear()
    3 -> go_back(): back rỗng -> ValueError
                    forward.append(current); current = back.pop()
    4 -> go_forward(): forward rỗng -> ValueError
                       back.append(current); current = forward.pop()
    5 -> đọc 1/2; history(): list(reversed(back | forward)); rỗng -> "(trống)"
    6 -> chào, thoát
    khác -> báo lựa chọn không hợp lệ
    ValueError ở bất kỳ bước nào -> in "Lỗi: <thông báo>", quay lại menu
```

Hàm nghiệp vụ không `input()`/`print()`; việc nhập xuất nằm trong `main.py`. Mọi kiểm tra lỗi làm trước khi sửa dữ liệu nên lỗi không để lại trạng thái nửa vời.

## 4. `current`, `back`, `forward` sau từng thao tác

Màn hình mẫu và các lượt sau trong bộ kiểm tra (`back`: cũ nhất → gần nhất; `forward`: đáy → đỉnh):

| # | Thao tác | current | back | forward | Kết quả |
|---|---|---|---|---|---|
| 0 | bắt đầu | A100 | [] | [] | |
| 1 | 3 Quay lại | A100 | [] | [] | Lỗi: Không có bài để quay lại |
| 2 | 2 `a201` | A201 | [A100] | [] | Đang đọc: A201 |
| 3 | 2 `A202` | A202 | [A100, A201] | [] | Đang đọc: A202 |
| 4 | 2 `A202` | A202 | [A100, A201] | [] | Lỗi: Bạn đang đọc bài A202 |
| 5 | 2 `B12` | A202 | [A100, A201] | [] | Lỗi: Mã bài phải có dạng... |
| 6 | 3 Quay lại | A201 | [A100] | [A202] | Đang đọc: A201 |
| 7 | 3 Quay lại | A100 | [] | [A202, A201] | Đang đọc: A100 |
| 8 | 5 → 2 | A100 | [] | [A202, A201] | A201, A202 (không đổi) |
| 9 | 4 Tiến tới | A201 | [A100] | [A202] | Đang đọc: A201 |
| 10 | 2 `A305` | A305 | [A100, A201] | [] | forward bị xóa (Bẫy 1) |
| 11 | 4 Tiến tới | A305 | [A100, A201] | [] | Lỗi: Không có bài để tiến tới |
| 12 | 5 → 1 | A305 | [A100, A201] | [] | A201, A100 (không đổi) |
| 13 | 2 `A306` | A306 | [A100, A201, A305] | [] | |
| 14 | 2 `A307` | A307 | [A100, A201, A305, A306] | [] | |
| 15 | 2 `A308` | A308 | [A100, A201, A305, A306, A307] | [] | back đầy 5 |
| 16 | 2 `A309` | A309 | [A201, A305, A306, A307, A308] | [] | A100 rơi ra (Bẫy 2) |
| 17 | 5 → 1 | A309 | không đổi | [] | A308, A307, A306, A305, A201 |
| 18 | 5 → 2 | A309 | không đổi | [] | (trống) |
| 19 | 5 → `x` | | | | Lựa chọn không hợp lệ. |
| 20 | `x` | | | | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |
| 21 | 6 | | | | Cảm ơn bạn đã đọc VnExpress! |

## 5. Vì sao xóa phần tử đầu list mỗi lần đầy là chậm và dễ sai

- `list.pop(0)` / `del lst[0]` phải dồn toàn bộ phần tử còn lại lên một ô, nên tốn O(n) mỗi lần. Với n nhỏ (5) thì chưa thấy, nhưng cách làm không co giãn và lặp lại ở mọi lần mở bài khi đã đầy.
- Dễ sai: người viết phải tự nhớ kiểm tra `len(lst) == 5` ở **mọi** chỗ thêm bài (mở bài, Tiến tới). Quên một chỗ thì list phình ra; kiểm tra sai thứ tự (xóa trước khi thêm, hoặc xóa sau khi đã đổi `current`) thì xóa nhầm đúng bài vừa đọc, là lỗi của bản cũ.

`deque(maxlen=5)`: khi đã đủ 5 phần tử mà `append`, deque tự bỏ phần tử ở đầu bên kia (bài cũ nhất) rồi mới thêm phần tử mới ở cuối, trong O(1) và không báo lỗi. Số bài luôn ≤ 5 và bài vừa thêm luôn được giữ, nên không cần viết thêm đoạn kiểm tra nào.

## 6. Big-O (n = số bài trong cấu trúc, tối đa 5 cho `back`)

| Thao tác | Độ phức tạp | Ghi chú |
|---|---|---|
| `check_code` | O(1) | chuỗi 4 ký tự |
| `back.append` (kể cả khi đầy) | O(1) | deque tự bỏ phần tử đầu |
| `back.pop()` | O(1) | pop ở cuối |
| `forward.append` / `forward.pop()` | O(1) amortized / O(1) | ngăn xếp ở cuối list |
| `forward.clear()` | O(k), k = số bài trong forward | chạy một lần mỗi lần mở bài |
| `visit` | O(k) (k ≤ số bài đã tiến tới) | phần còn lại O(1) |
| `go_back`, `go_forward` | O(1) | |
| `history` | O(n) | tạo list mới để đảo, không sửa dữ liệu |
| Xóa đầu list (`pop(0)`, bản cũ) | O(n) | để so sánh |
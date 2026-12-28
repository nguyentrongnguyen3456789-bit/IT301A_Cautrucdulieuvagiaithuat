# Phân tích và thiết kế: cước taxi Vinasun

Quãng đường được lưu bằng số nguyên theo đơn vị 0,1 km (12.5 km là 125). `LIMITS = [10, 100, 300]` là các ngưỡng 1 km, 10 km, 30 km. `RATES` chứa đơn giá 4 bậc của từng loại xe.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng cước | Không có | 4 dòng bậc cước của loại xe đang chọn | Không có |
| 2. Chọn loại xe | `str`: 4 hoặc 7 | `Đang tính cho xe <4/7> chỗ` | `Loại xe phải là 4 hoặc 7` (giữ xe cũ) |
| 3. Một chuyến | Quãng đường (`str`) | `<km> \| bậc <b> \| <cước>` | `Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân` |
| 4. Nhiều chuyến | `str`, các chuyến cách nhau bởi `;` | Từng chuyến và `Tổng <n> chuyến: <cước>` | `Chuyến thứ <k>: <lỗi>`, `Chưa nhập chuyến nào` |
| 5. Thoát | Không có | `Tạm biệt!` | Không có |

Các thông báo lỗi được in sau `Lỗi:`. Chọn menu ngoài 1-5 thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

Các bẫy (xe 4 chỗ):

| Bẫy | Input | Output |
|---|---|---|
| 1. Đúng ngưỡng | 1 / 10 / 30 km | Bậc 1 / 2 / 3: 12.000đ / 154.200đ / 426.200đ |
| 1. Vừa qua ngưỡng | 10.1 km | Bậc 3: 155.560đ |
| 2. Quãng đường sai | 0, 1000, 12.55, 1,5, 5., chữ | Báo lỗi, không tính |
| 3. Lũy tiến | 12.5 km | 188.200đ (không phải 125 × 13.600 / 10 = 170.000đ) |
| 4. Một chuyến sai | `3; 0; 5` | `Lỗi: Chuyến thứ 2: ...`, không in chuyến nào và không in tổng |
| 5. Đối soát | 100.000 chuyến | Xong trong 2 giây; `tier_of` không dùng `if`, `for`, `while` |

## 2. Luồng chương trình và menu phụ

```
car = "4"
lặp:
    in menu (kèm loại xe), đọc lựa chọn
    nếu 1: in bảng cước của car
    nếu 2: in menu phụ (4 / 7), đọc loại xe
           car = check_car(...)   # sai thì car không đổi
           in "Đang tính cho ..."
    nếu 3: tenths = parse_km(...)
           in quãng đường, bậc, cước
    nếu 4: rows = many_trips(car, ...)   # kiểm tra hết rồi mới in
           in từng chuyến và tổng
    nếu 5: thoát
    khác:  báo lựa chọn không hợp lệ
    nếu có ValueError: in "Lỗi: ..." rồi quay lại menu
in "Tạm biệt!"
```

`many_trips` tính xong toàn bộ danh sách rồi mới trả về. Nếu có một chuyến sai thì hàm báo lỗi ngay, nên `main.py` chưa in gì cả.

## 3. bisect_left hay bisect_right: bảng bậc

Chọn **`bisect_left`**. Khi giá trị bằng đúng một ngưỡng, `bisect_left` trả vị trí **của ngưỡng đó** (bậc dưới), còn `bisect_right` trả vị trí **sau ngưỡng** (bậc trên). Đề yêu cầu "đến 10 km" gồm cả 10 km nên phải dùng `bisect_left`.

| Quãng đường | tenths | bisect_left → bậc | bisect_right → bậc |
|---|---|---|---|
| 1 km | 10 | 0 → **bậc 1** | 1 → bậc 2 (sai) |
| 1.1 km | 11 | 1 → **bậc 2** | 1 → bậc 2 |
| 10 km | 100 | 1 → **bậc 2** | 2 → bậc 3 (sai) |
| 10.1 km | 101 | 2 → **bậc 3** | 2 → bậc 3 |
| 30 km | 300 | 2 → **bậc 3** | 3 → bậc 4 (sai) |
| 30.1 km | 301 | 3 → **bậc 4** | 3 → bậc 4 |

Hai hàm chỉ khác nhau khi quãng đường bằng đúng ngưỡng.

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

### Giải thuật

1. Tìm bậc cuối mà chuyến đi chạm tới: `tier = tier_of(tenths)`.
2. Đặt `total = 0`, `low = 0`.
3. Với mỗi bậc `k` trước bậc cuối: cộng `(LIMITS[k] - low) * rates[k] // 10`, rồi đặt `low = LIMITS[k]`.
4. Bậc cuối: cộng `(tenths - low) * rates[tier] // 10`.

Chia 10 vì quãng đường tính theo 0,1 km còn đơn giá tính theo km.

### Chạy tay 12.5 km, xe 4 chỗ

`tenths = 125`, `tier = bisect_left([10, 100, 300], 125) = 2` (bậc 3).

| Bậc | low | Đến | Phần trong bậc | Đơn giá | Tiền | total |
|---|---|---|---|---|---|---|
| 1 | 0 | 10 | 10 (1 km) | 12.000 | 12.000 | 12.000 |
| 2 | 10 | 100 | 90 (9 km) | 15.800 | 142.200 | 154.200 |
| 3 | 100 | 125 | 25 (2,5 km) | 13.600 | 34.000 | **188.200** |

### Vì sao lưu theo 0,1 km

Số thực trong máy tính không lưu chính xác được nhiều số thập phân. Ví dụ `(10.1 - 10) * 13600` cho ra `1359.9999999999952` chứ không phải `1360`, cắt phần lẻ sẽ thiếu 1 đồng. Dùng số nguyên (`101 - 100 = 1`, `1 * 13600 // 10 = 1360`) thì đúng tuyệt đối.

## 5. Thêm bậc mới; Big-O

### Thêm một bậc

Ví dụ thêm bậc "trên 50 km":

- Thêm `500` vào `LIMITS`.
- Thêm một đơn giá vào `RATES["4"]` và `RATES["7"]`.

`tier_of`, `fare` và `show_table` không phải sửa vì chúng đọc theo `LIMITS` và `RATES`. Với chuỗi `if ... elif` thì phải thêm nhánh, sửa điều kiện của bậc cũ và công thức tính tiền, dễ nhầm dấu `<` và `<=`.

Lưu ý: hàm `slow_fare` trong `kiem_tra.py` ghi sẵn 4 bậc, nên khi đổi bảng cước thật thì bộ kiểm tra cũng cần cập nhật.

### Big-O (m là số bậc)

| Thao tác | Big-O | Giải thích |
|---|---|---|
| `tier_of` | O(log m) | Tìm kiếm nhị phân trên list ngưỡng |
| `fare` | O(m) | Cộng tối đa m bậc |
| `many_trips` | O(n × m) | n chuyến; vì m = 4 cố định nên coi như O(n) |

(Chưa tính độ dài chuỗi nhập của mỗi chuyến vì rất ngắn.)

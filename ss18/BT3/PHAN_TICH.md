
# PHÂN TÍCH VÀ THIẾT KẾ: LỊCH SUẤT CHIẾU GALAXY

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem suất theo giờ | Lựa chọn menu phụ (chuỗi) | Danh sách suất theo giờ tăng dần, cùng giờ thì xếp theo mã suất tăng dần. In số lượt sắp xếp. | Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. |
| Xem suất theo ghế | Lựa chọn menu phụ (chuỗi) | Danh sách suất theo số ghế trống giảm dần, cùng số ghế thì xếp theo mã suất tăng dần. In số lượt sắp xếp. | Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. |
| Thêm suất chiếu | Mã suất (str), tên phim (str), giờ chiếu (str), số ghế (str) | Thêm suất mới vào danh sách và thông báo mã suất vừa thêm. | Mã suất trống hoặc đã có; tên phim không được để trống; giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59; số ghế phải là số nguyên từ 0 đến 200. |
| Đặt vé | Mã suất (str), số vé cần đặt (str) | Đặt vé thành công và in số ghế còn lại. | Số vé phải từ 1 đến 10; không có suất; suất không đủ ghế. |
| Thoát | Lựa chọn menu (str) | In lời cảm ơn và kết thúc chương trình. | Không có. |

**Quy ước khi hiển thị:**
- Suất có 0 ghế trống hiển thị `Hết vé`.
- Suất còn ghế hiển thị `<số ghế> ghế trống`.
- Mã suất được chuẩn hóa thành chữ in hoa và bỏ khoảng trắng ở hai đầu.
- Khi nhập sai chức năng menu chính, chương trình thông báo `Lựa chọn không hợp lệ.`

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo danh sách suất chiếu bằng hàm `make_shows()`.
2. Hiển thị menu chính và nhận lựa chọn của người dùng.
3. Xử lý theo lựa chọn:
   - **Chọn 1 – Xem suất chiếu:**
     - Hiển thị menu phụ gồm 2 cách xếp.
     - Chọn 1: gọi `sort_shows(shows, "gio")`.
     - Chọn 2: gọi `sort_shows(shows, "ghe")`.
     - Nếu nhập sai, thông báo lỗi và quay lại menu chính.
     - In danh sách suất đã xếp và số lượt sắp xếp.
   - **Chọn 2 – Thêm suất chiếu:**
     - Nhập mã suất, tên phim, giờ chiếu và số ghế.
     - Gọi `add_show()` để kiểm tra dữ liệu.
     - Nếu hợp lệ, thêm suất vào danh sách.
     - Nếu không hợp lệ, in thông báo lỗi.
   - **Chọn 3 – Đặt vé:**
     - Nhập mã suất và số vé cần đặt.
     - Gọi `book()` để kiểm tra mã suất, số vé và số ghế còn lại.
     - Nếu hợp lệ, trừ số ghế tương ứng.
     - Nếu không hợp lệ, in thông báo lỗi.
   - **Chọn 4 – Thoát:** in lời cảm ơn và kết thúc vòng lặp.
   - Nếu lựa chọn khác, thông báo không hợp lệ.
4. Nếu chưa thoát, quay lại menu chính.

## 3. Hàm so sánh cho hai cách xếp

Sử dụng hai tiêu chí so sánh trong Bubble Sort.

**Cách 1: Xếp theo giờ chiếu tăng dần**

- So sánh giờ chiếu trước.
- Nếu hai suất cùng giờ, so sánh mã suất theo thứ tự tăng dần.
- Suất đứng trước nếu bộ `(giờ chiếu, mã suất)` nhỏ hơn.

Ví dụ: S2 lúc 09:15 đứng trước S4 lúc 10:45.

**Cách 2: Xếp theo ghế trống giảm dần**

- So sánh số ghế trống trước, số ghế nhiều hơn đứng trước.
- Nếu hai suất có cùng số ghế, so sánh mã suất theo thứ tự tăng dần.
- Suất đứng trước nếu bộ `(-số ghế trống, mã suất)` nhỏ hơn.

Ví dụ: S1 và S5 cùng có 42 ghế trống thì S1 đứng trước S5.

**Lưu ý:** Hàm `sort_shows()` tạo danh sách mới trước khi sắp xếp, vì vậy không làm thay đổi danh sách suất chiếu ban đầu.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật

Bubble Sort so sánh từng cặp phần tử đứng cạnh nhau. Nếu hai phần tử sai thứ tự thì đổi chỗ cho nhau.

Sử dụng biến `swapped` làm cờ:
- Đầu mỗi lượt, đặt `swapped = False`.
- Khi có đổi chỗ, đặt `swapped = True`.
- Kết thúc lượt, nếu `swapped` vẫn là `False` thì danh sách đã được sắp xếp và dừng thuật toán.
- Nếu có đổi chỗ, tiếp tục lượt tiếp theo.

Biến `passes` dùng để đếm số lượt đã thực hiện, bao gồm cả lượt cuối không có hoán đổi.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[ Sao chép danh sách suất chiếu ]
    B --> C[Khởi tạo i = 0]
    C --> D{ i < n - 1? }
    D -- Không --> K[Trả danh sách mới và số lượt]
    D -- Có --> E[swapped = False, tăng passes]
    E --> F[Khởi tạo j = 0]
    F --> G{j < n - 1 - i?}
    G -- Có --> H{Hai suất sai thứ tự?}
    H -- Có --> I[Đổi chỗ, swapped = True]
    H -- Không --> J[Tăng j]
    I --> J
    J --> G
    G -- Không --> L{swapped == False?}
    L -- Có --> K
    L -- Không --> M[Tăng i]
    M --> D
    K --> N([Kết thúc])
```

### 4.3. Chạy tay theo giờ chiếu

Dữ liệu ban đầu:

| Mã suất | Giờ chiếu |
|---|---|
| S1 | 19:30 |
| S2 | 09:15 |
| S3 | 14:00 |
| S4 | 10:45 |
| S5 | 21:50 |

Yêu cầu: sắp xếp giờ chiếu tăng dần, nếu cùng giờ thì mã suất tăng dần.

**Lượt 1:**

- So sánh S1 (19:30) và S2 (09:15): đổi chỗ.
- So sánh S1 (19:30) và S3 (14:00): đổi chỗ.
- So sánh S1 (19:30) và S4 (10:45): đổi chỗ.
- So sánh S1 (19:30) và S5 (21:50): không đổi.

Danh sách sau lượt 1:

`S2 - S3 - S4 - S1 - S5`

`swapped = True`

**Lượt 2:**

- So sánh S2 (09:15) và S3 (14:00): không đổi.
- So sánh S3 (14:00) và S4 (10:45): đổi chỗ.
- So sánh S3 (14:00) và S1 (19:30): không đổi.

Danh sách sau lượt 2:

`S2 - S4 - S3 - S1 - S5`

`swapped = True`

**Lượt 3:**

- So sánh S2 (09:15) và S4 (10:45): không đổi.
- So sánh S4 (10:45) và S3 (14:00): không đổi.
- So sánh S3 (14:00) và S1 (19:30): không đổi.

Danh sách sau lượt 3:

`S2 - S4 - S3 - S1 - S5`

`swapped = False`

Thuật toán dừng vì không có cặp phần tử nào cần đổi chỗ.

**Kết quả cuối cùng:**

| Thứ tự | Mã suất | Giờ chiếu |
|---|---|---|
| 1 | S2 | 09:15 |
| 2 | S4 | 10:45 |
| 3 | S3 | 14:00 |
| 4 | S1 | 19:30 |
| 5 | S5 | 21:50 |

Tổng số lượt thực hiện: **3 lượt**.

### 4.4. Vì sao cần lượt cuối không hoán đổi?

Lượt cuối không có hoán đổi giúp xác nhận rằng toàn bộ danh sách đã đúng thứ tự. Nếu bỏ lượt này, thuật toán có thể dừng khi danh sách vẫn chưa được kiểm tra đầy đủ.

Cờ `swapped` giúp thuật toán dừng sớm, tránh thực hiện các lượt không cần thiết khi danh sách đã được sắp xếp.

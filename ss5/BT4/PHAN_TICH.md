
# PHÂN TÍCH – EVN NEIGHBORHOOD BILLING CLI

## 1. Phân tích Input / Output

### Chức năng 1 – Xem tiền điện

**Trường hợp 1: Xem tất cả các hộ**

- Input: Lựa chọn 1 trong menu phụ.
- Xử lý:
  - Lấy chỉ số mới trừ chỉ số cũ để tính số kWh.
  - Gọi hàm bill() để tính tiền điện.
- Output: In mã khách hàng, tên chủ hộ, số kWh và tiền điện.

**Trường hợp 2: Xem chi tiết từng bậc**

- Input: Lựa chọn 2 và mã khách hàng.
- Xử lý:
  - Tìm hộ theo mã khách hàng.
  - Tính số điện tiêu thụ.
  - Gọi breakdown() để lấy tiền điện từng bậc.
- Output: In số kWh và tiền điện của từng bậc.

**Các trường hợp đặc biệt:**

- Hộ không dùng điện: In "Tháng này không dùng điện."
- Mã khách hàng không tồn tại: Báo lỗi.
- Chọn sai menu phụ: In "Lựa chọn không hợp lệ."

### Chức năng 2 – Ghi chỉ số mới

- Input:
  - Mã khách hàng.
  - Chỉ số mới.
- Xử lý:
  - Tìm hộ theo mã.
  - Kiểm tra chỉ số mới có phải số nguyên không âm.
  - Kiểm tra chỉ số mới không nhỏ hơn chỉ số cũ.
  - Nếu hợp lệ thì cập nhật chỉ số mới.
  - Tính lại số điện và tiền điện.
- Output: In thông báo đã ghi chỉ số mới.

**Các trường hợp sai:**

- Không có mã khách hàng: Báo "Không có khách hàng <MÃ>".
- Chỉ số không phải số nguyên không âm: Báo lỗi.
- Chỉ số mới nhỏ hơn chỉ số cũ: Báo lỗi kèm chỉ số cũ.
- Khi dữ liệu sai, thông tin của hộ không bị thay đổi.

### Chức năng 3 – Tổng tiền cả tổ

- Input: Danh sách các hộ và bảng giá điện.
- Xử lý: Gọi total_bill() để tính tổng tiền điện của tất cả hộ.
- Output: In tổng tiền điện cả tổ.
- Nếu danh sách rỗng: Trả về 0.

### Chức năng 4 – Hộ dùng nhiều điện nhất

- Input: Danh sách các hộ.
- Xử lý: Gọi top_user() để tìm hộ có số kWh lớn nhất.
- Output: In mã khách hàng, tên chủ hộ và số kWh.
- Nếu có hai hộ bằng nhau: Chọn hộ đứng trước.
- Nếu danh sách rỗng: Trả về None.

### Chức năng 5 – Thoát

- Input: Chọn 5.
- Output: In "Đã chốt sổ ghi điện. Tạm biệt!" và kết thúc chương trình.

**Trường hợp menu chính sai:**

In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

---

## 2. Luồng hoạt động của chương trình

1. Khởi tạo danh sách hộ bằng make_customers().
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Nếu chọn 1:
   - Hiển thị menu phụ.
   - Xem tất cả hộ hoặc xem chi tiết từng bậc.
5. Nếu chọn 2:
   - Nhập mã khách hàng và chỉ số mới.
   - Kiểm tra dữ liệu.
   - Cập nhật nếu hợp lệ.
6. Nếu chọn 3:
   - Tính tổng tiền điện cả tổ.
7. Nếu chọn 4:
   - Tìm hộ dùng nhiều điện nhất.
8. Nếu chọn 5:
   - In lời chào và kết thúc.
9. Nếu nhập sai:
   - In thông báo lỗi.
   - Quay lại menu để tiếp tục.

---

## 3. Phân tích các hàm đệ quy

### 3.1. Hàm bill(kwh, tiers)

**Mục đích:**

Tính tiền điện theo bảng giá bậc thang.

**Trường hợp cơ sở:**

- Nếu kWh <= 0 thì trả về 0.
- Nếu không còn bậc giá thì trả về 0.
- Nếu gặp bậc cuối có giới hạn None thì lấy toàn bộ số điện còn lại nhân với đơn giá.

**Bước đệ quy:**

1. Lấy giới hạn kWh và đơn giá của bậc hiện tại.
2. Tính số điện thuộc bậc hiện tại.
3. Nhân số điện với đơn giá.
4. Gọi lại bill() với số điện còn lại và danh sách bậc tiếp theo.
5. Cộng tiền bậc hiện tại với tiền các bậc tiếp theo.

**Vì sao hàm dừng?**

Mỗi lần gọi, hàm chuyển sang danh sách bậc tiếp theo bằng tiers[1:].

Danh sách bậc ngày càng ngắn. Khi hết bậc hoặc hết điện thì hàm trả về 0.

Do đó hàm chắc chắn dừng.

### 3.2. Chạy tay bill(230, TIERS)

Bảng giá:

- Bậc 1: 50 kWh × 1.893đ
- Bậc 2: 50 kWh × 1.956đ
- Bậc 3: 100 kWh × 2.271đ
- Bậc 4: 100 kWh × 2.860đ
- Bậc 5: 100 kWh × 3.197đ
- Bậc 6: Không giới hạn, 3.302đ/kWh

**Tầng 1:**

- Số điện còn lại: 230 kWh.
- Bậc 1 sử dụng 50 kWh.
- Tiền: 50 × 1.893 = 94.650đ.
- Còn lại: 180 kWh.
- Gọi bill(180, tiers tiếp theo).

**Tầng 2:**

- Số điện còn lại: 180 kWh.
- Bậc 2 sử dụng 50 kWh.
- Tiền: 50 × 1.956 = 97.800đ.
- Còn lại: 130 kWh.
- Gọi bill(130, tiers tiếp theo).

**Tầng 3:**

- Số điện còn lại: 130 kWh.
- Bậc 3 sử dụng 100 kWh.
- Tiền: 100 × 2.271 = 227.100đ.
- Còn lại: 30 kWh.
- Gọi bill(30, tiers tiếp theo).

**Tầng 4:**

- Số điện còn lại: 30 kWh.
- Bậc 4 sử dụng 30 kWh.
- Tiền: 30 × 2.860 = 85.800đ.
- Còn lại: 0 kWh.
- Gọi bill(0, tiers tiếp theo).

**Tầng 5:**

- kWh = 0.
- Trả về 0.
- Kết thúc đệ quy.

**Kết quả:**

94.650 + 97.800 + 227.100 + 85.800 = 505.350đ.

Vậy bill(230, TIERS) = 505.350đ.

### 3.3. Độ sâu đệ quy của bill()

Độ sâu đệ quy phụ thuộc vào số bậc điện trong danh sách tiers, không phụ thuộc trực tiếp vào số kWh.

Ví dụ:

- 40 kWh chỉ cần xử lý bậc 1.
- 230 kWh cần xử lý 4 bậc.
- 500 kWh phải xử lý đến bậc cuối.

Bảng giá có 6 bậc nên số lần gọi được giới hạn bởi số bậc.

Kể cả khách hàng dùng điện rất lớn, bậc cuối vẫn nhận toàn bộ phần điện còn lại nên không phải gọi đệ quy vô hạn.

### 3.4. Hàm breakdown(kwh, tiers)

**Mục đích:**

Trả về danh sách chi tiết số điện và tiền điện của từng bậc.

**Trường hợp cơ sở:**

Nếu kWh <= 0 hoặc không còn bậc giá thì trả về danh sách rỗng [].

**Bước đệ quy:**

1. Lấy giới hạn và đơn giá của bậc hiện tại.
2. Tính số kWh sử dụng ở bậc đó.
3. Tạo bộ dữ liệu gồm số bậc, số kWh và tiền điện.
4. Gọi lại breakdown() với số điện còn lại, danh sách bậc tiếp theo và số bậc tăng lên 1.
5. Ghép kết quả hiện tại với kết quả tiếp theo.

**Vì sao hàm dừng?**

Mỗi lần gọi, danh sách tiers giảm đi một bậc và số điện còn lại cũng giảm.

Khi hết điện hoặc hết bậc, hàm trả về danh sách rỗng.

Trường hợp 0 kWh sẽ trả về [] nên không có bậc nào được in.

### 3.5. Hàm total_bill(customers, tiers)

**Mục đích:**

Tính tổng tiền điện của tất cả hộ trong tổ dân phố.

**Trường hợp cơ sở:**

Nếu danh sách customers rỗng thì trả về 0.

**Bước đệ quy:**

1. Lấy hộ đầu tiên trong danh sách.
2. Tính số điện tiêu thụ của hộ đó.
3. Gọi bill() để tính tiền điện.
4. Gọi lại total_bill() với danh sách hộ còn lại.
5. Cộng tiền hộ đầu tiên với tổng tiền các hộ tiếp theo.

**Vì sao hàm dừng?**

Mỗi lần gọi, danh sách customers giảm đi một hộ thông qua customers[1:].

Khi danh sách rỗng, hàm trả về 0 và kết thúc.

### 3.6. Hàm top_user(customers)

**Mục đích:**

Tìm hộ có lượng điện tiêu thụ lớn nhất.

**Trường hợp cơ sở:**

- Nếu danh sách rỗng thì trả về None.
- Nếu chỉ còn một hộ thì trả về hộ đó.

**Bước đệ quy:**

1. Gọi top_user() với danh sách bỏ đi hộ đầu tiên.
2. Nhận kết quả là hộ dùng nhiều điện nhất trong phần còn lại.
3. So sánh số kWh của hộ đầu tiên với hộ vừa tìm được.
4. Nếu hộ đầu tiên có số điện lớn hơn hoặc bằng thì giữ hộ đầu tiên.
5. Ngược lại trả về hộ dùng nhiều điện hơn trong phần còn lại.

**Vì sao hàm dừng?**

Mỗi lần gọi, danh sách giảm một hộ.

Khi chỉ còn một hộ, hàm trả về hộ đó và kết thúc.

Dùng toán tử >= giúp nếu hai hộ bằng nhau thì hộ đứng trước được giữ lại.

Không cần sử dụng max().

---

## 4. Phân tích độ sâu đệ quy

### Hàm bill()

- Phụ thuộc vào số bậc giá điện.
- Không phụ thuộc trực tiếp vào số kWh.
- Với bảng giá có 6 bậc, số tầng gọi tối đa bị giới hạn bởi 6 bậc.

### Hàm total_bill()

- Phụ thuộc vào số lượng hộ dân.
- Mỗi lần gọi xử lý một hộ rồi gọi tiếp với danh sách còn lại.
- Nếu có 400 hộ thì cần khoảng 401 lần gọi, tính cả lần gọi với danh sách rỗng.

### Nếu tổ dân phố có 2.000 hộ thì sao?

Với 2.000 hộ:

- total_bill() cần khoảng 2.001 tầng gọi.
- top_user() cần khoảng 2.000 tầng gọi.
- Python thường có giới hạn đệ quy mặc định khoảng 1.000 tầng.

Vì vậy, hai hàm có thể gặp lỗi RecursionError khi xử lý 2.000 hộ.

Trong bài kiểm tra có 400 hộ, số tầng gọi vẫn thấp hơn giới hạn thông thường nên chương trình chạy được.

Nếu triển khai thực tế với 2.000 hộ, cần thiết kế lại cách xử lý hoặc chia dữ liệu thành các nhóm nhỏ để tránh vượt giới hạn đệ quy.

---

## 5. Kết luận

Chương trình sử dụng đệ quy để thực hiện bốn chức năng tính toán chính:

- bill(): Tính tiền điện theo bậc thang.
- breakdown(): Tính chi tiết tiền điện từng bậc.
- total_bill(): Tính tổng tiền điện của cả tổ.
- top_user(): Tìm hộ sử dụng nhiều điện nhất.

Các trường hợp đặc biệt như không dùng điện, ranh giới bậc giá, bậc cuối không giới hạn, nhập chỉ số sai và hai hộ có số điện bằng nhau đều được xử lý.

Chương trình có menu và xử lý lỗi để người dùng có thể tiếp tục thao tác khi nhập sai.

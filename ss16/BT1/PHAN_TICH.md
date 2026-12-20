# PHÂN TÍCH – WINMART MEMBER POINTS CLI

## 1. Cấu trúc dữ liệu

Sử dụng `dict` để lưu thành viên:

- Key: số điện thoại đã chuẩn hóa, gồm đúng 10 chữ số và bắt đầu bằng `0`.
- Value: số điểm hiện có của thành viên.
- Ví dụ: `{"0912345678": 120}`.

Chuẩn hóa bằng cách bỏ khoảng trắng và dấu chấm trước khi kiểm tra hoặc tra cứu. Vì vậy `0912 345 678`, `0912.345.678` và `0912345678` được xem là cùng một số.

## 2. Input / Output từng chức năng

| Chức năng | Input | Output khi thành công | Trường hợp lỗi |
|---|---|---|---|
| 1. Tra điểm | Số điện thoại | In số điện thoại chuẩn hóa và số điểm | Số sai định dạng; không có thành viên |
| 2. Đăng ký | Số điện thoại | Thêm thành viên với 0 điểm | Số sai định dạng; số đã đăng ký |
| 3. Tích điểm | Số điện thoại, số tiền hóa đơn | Điểm cộng = số tiền // 1000; cập nhật tổng điểm | Không có thành viên; số tiền không phải số nguyên hoặc nhỏ hơn 1000 |
| 4. Đổi điểm | Số điện thoại, số điểm muốn đổi | Trừ điểm và trả về số điểm còn lại | Không có thành viên; điểm đổi không phải số nguyên dương; không đủ điểm |
| 5. Hủy thẻ | Số điện thoại | Xóa thành viên, trả về số điểm bị hủy | Số sai định dạng; không có thành viên |
| 6. Thoát | Không có | In số thành viên hiện tại và kết thúc | Không có |

## 3. Xử lý các trường hợp biên

- Số điện thoại có dấu cách hoặc dấu chấm: chuẩn hóa trước khi xử lý.
- Số điện thoại rỗng, có chữ, không đủ hoặc vượt 10 chữ số, hoặc không bắt đầu bằng `0`: báo `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`.
- Đăng ký số đã tồn tại: báo `Số điện thoại đã là thành viên`, không thay đổi dict.
- Số tiền rỗng, có chữ, số âm, số thập phân hoặc nhỏ hơn 1000: báo `Số tiền phải là số nguyên từ 1000 trở lên`, không cộng điểm.
- Số điểm đổi rỗng, có chữ, số âm, số thập phân hoặc bằng 0: báo `Số điểm đổi phải là số nguyên dương`, không trừ điểm.
- Đổi nhiều điểm hơn số đang có: báo `Không đủ điểm (hiện có <điểm>)`, không thay đổi điểm.
- Sau khi hủy thẻ, các thao tác tra cứu, tích hoặc đổi điểm đều báo không có thành viên.
- Lựa chọn menu ngoài 1–6: thông báo không hợp lệ và tiếp tục vòng lặp.

## 4. Luồng chương trình

1. Tạo dict thành viên mẫu bằng `make_members()`.
2. Hiển thị menu và nhận lựa chọn.
3. Với lựa chọn 1–5, nhận dữ liệu, gọi hàm nghiệp vụ tương ứng và in kết quả.
4. Nếu hàm nghiệp vụ phát sinh `ValueError`, in `Lỗi: ` kèm nội dung lỗi; chương trình không kết thúc.
5. Nếu chọn 6, in số thành viên hiện có và thoát.
6. Nếu lựa chọn không hợp lệ, thông báo lỗi menu và hiển thị lại menu.

## 5. Độ phức tạp và lý do dùng dict

Với `n` thành viên:

- List: tìm theo số điện thoại phải duyệt tuần tự. Trung bình cần khoảng `n/2` phép so sánh, trường hợp xấu nhất là `n`. Độ phức tạp `O(n)`.
- Dict: tính hash của key rồi truy cập vị trí tương ứng. Trung bình `O(1)` cho tra cứu, thêm và xóa; trường hợp xấu nhất có thể là `O(n)` nếu xảy ra nhiều va chạm hash.

Với 200.000 thành viên và 100.000 lượt tra cứu:

- List: trung bình khoảng `100.000 × 100.000 = 10.000.000.000` phép so sánh.
- Dict: trung bình khoảng 100.000 thao tác tra cứu theo key (không phải duyệt 200.000 phần tử ở mỗi lượt).

Do đó dict phù hợp hơn khi cần tra cứu thành viên liên tục tại quầy thu ngân.

## 6. Vì sao phải chuẩn hóa trước khi tra dict?

Dict tra cứu theo key chính xác. Nếu lưu key `0912345678` nhưng người dùng nhập `0912 345 678`, hai chuỗi khác nhau nên phép kiểm tra key sẽ không tìm thấy thành viên. Nếu đăng ký trực tiếp chuỗi chưa chuẩn hóa, hệ thống còn có thể tạo nhiều thẻ cho cùng một số điện thoại.

Vì vậy phải chuẩn hóa trước khi kiểm tra tồn tại, tra cứu, đăng ký, tích điểm, đổi điểm và hủy thẻ để bảo đảm một số điện thoại chỉ tương ứng với một key.

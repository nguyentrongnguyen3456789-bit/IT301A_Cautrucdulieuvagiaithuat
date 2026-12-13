# PHÂN TÍCH – ZALO DRAFT UNDO CLI

## 1. Dữ liệu và cấu trúc

- `Draft.words`: Danh sách các từ trong tin nhắn, giữ đúng thứ tự.
- `undo_stack`: Lưu các thao tác đã thực hiện nhưng có thể hoàn tác.
- `redo_stack`: Lưu các thao tác vừa được hoàn tác và có thể làm lại.
- Mỗi thao tác được lưu dưới dạng tuple: `("gõ", từ)` hoặc `("xóa", từ)`.
- `ArrayStack` dùng list `_items`, phần tử cuối list là đỉnh ngăn xếp.

Khi chạy chương trình, nội dung ban đầu là `["Chào", "anh", "Hùng"]`. Đây là nội dung có sẵn, không phải thao tác vừa gõ trong phiên nên hai ngăn xếp ban đầu rỗng.

## 2. Input / Output theo chức năng

| Chức năng | Input | Xử lý | Output |
|---|---|---|---|
| 1. Xem tin nhắn | Chọn `1` | Ghép các từ bằng dấu cách | `Tin nhắn: ...`; nếu không có từ thì `(trống)` |
| 2. Gõ một từ | Chọn `2`, nhập từ | Kiểm tra dữ liệu, thêm từ vào cuối, lưu thao tác vào Undo và xóa Redo | Thành công: `Tin nhắn: ...`; sai: thông báo lỗi |
| 3. Xóa từ cuối | Chọn `3` | Lấy từ cuối, lưu thao tác vào Undo và xóa Redo | Thành công: `Đã xóa "từ". Tin nhắn: ...`; nếu rỗng: báo lỗi |
| 4. Hoàn tác | Chọn `4` | Lấy thao tác trên Undo, đảo ngược tác động và chuyển sang Redo | Thành công: `Đã hoàn tác (...)`; nếu Undo rỗng: báo lỗi |
| 5. Làm lại | Chọn `5` | Lấy thao tác trên Redo, thực hiện lại và chuyển về Undo | Thành công: `Đã làm lại (...)`; nếu Redo rỗng: báo lỗi |
| 6. Thoát | Chọn `6` | Kết thúc vòng lặp | `Đã lưu bản nháp. Tạm biệt!` |

### Các trường hợp dữ liệu sai

- Từ rỗng hoặc chỉ có khoảng trắng: báo `Mỗi lần gõ một từ, 1 đến 20 ký tự`.
- Từ có khoảng trắng ở giữa, ví dụ `hai từ`: báo lỗi gõ từ.
- Từ dài hơn 20 ký tự: báo lỗi gõ từ.
- Xóa khi tin nhắn rỗng: báo `Tin nhắn đang trống`.
- Hoàn tác khi Undo rỗng: báo `Không có thao tác để hoàn tác`.
- Làm lại khi Redo rỗng: báo `Không có thao tác để làm lại`.
- Lựa chọn menu không thuộc `1` đến `6`: báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`

Các lỗi nghiệp vụ được bắt tại menu để chương trình tiếp tục chạy, không bị dừng.

## 3. Luồng xử lý / mã giả

```text
Tạo Draft
Đặt nội dung ban đầu: Chào anh Hùng

Lặp:
    In menu
    Nhập lựa chọn

    Nếu chọn 1:
        In nội dung tin nhắn

    Nếu chọn 2:
        Nhập một từ
        Kiểm tra dữ liệu
        Nếu hợp lệ:
            Thêm từ vào cuối words
            Đẩy ("gõ", từ) vào Undo
            Xóa toàn bộ Redo
        Nếu không hợp lệ:
            In lỗi

    Nếu chọn 3:
        Nếu tin nhắn rỗng:
            In lỗi
        Ngược lại:
            Lấy từ cuối khỏi words
            Đẩy ("xóa", từ) vào Undo
            Xóa toàn bộ Redo

    Nếu chọn 4:
        Nếu Undo rỗng:
            In lỗi
        Ngược lại:
            Lấy thao tác khỏi Undo
            Đảo ngược thao tác trên words
            Đẩy thao tác sang Redo

    Nếu chọn 5:
        Nếu Redo rỗng:
            In lỗi
        Ngược lại:
            Lấy thao tác khỏi Redo
            Thực hiện lại thao tác trên words
            Đẩy thao tác sang Undo

    Nếu chọn 6:
        In lời chào và kết thúc

    Nếu lựa chọn khác:
        In thông báo lựa chọn không hợp lệ
```

## 4. Mô phỏng hai ngăn xếp theo màn hình mẫu

Quy ước: Phần tử bên phải là đỉnh Stack. Ban đầu tin nhắn là `Chào anh Hùng`; Undo và Redo đều rỗng.

| Bước | Thao tác | Tin nhắn | Undo (đáy → đỉnh) | Redo (đáy → đỉnh) |
|---|---|---|---|---|
| 0 | Bắt đầu | Chào anh Hùng | `[]` | `[]` |
| 1 | Xóa `Hùng` | Chào anh | `[("xóa", "Hùng")]` | `[]` |
| 2 | Gõ `Lan` | Chào anh Lan | `[("xóa", "Hùng"), ("gõ", "Lan")]` | `[]` |
| 3 | Hoàn tác gõ `Lan` | Chào anh | `[("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| 4 | Hoàn tác xóa `Hùng` | Chào anh Hùng | `[]` | `[("gõ", "Lan"), ("xóa", "Hùng")]` |

Lưu ý: Thao tác hoàn tác được chuyển từ Undo sang Redo, không bị mất. Vì vậy thao tác gần nhất được làm lại trước, đúng nguyên tắc LIFO.

## 5. Giải thích các bẫy

1. **Hoàn tác một lần xóa:** Thao tác `("xóa", "Hùng")` được đảo ngược bằng cách thêm `Hùng` trở lại cuối `words`.
2. **Thao tác mới sau khi hoàn tác:** Mỗi lần gõ hoặc xóa mới đều xóa sạch `redo_stack`, nên không thể làm lại nhánh thao tác cũ.
3. **Hoàn tác hết:** Khi Undo rỗng, tin nhắn có thể trở thành `(trống)`; hoàn tác tiếp thì báo lỗi, không làm chương trình dừng.
4. **Peek không lấy ra:** `peek()` chỉ đọc `_items[-1]`; không thay đổi list nên gọi nhiều lần vẫn cùng phần tử và `size()` không đổi.
5. **Nhập sai:** Kiểm tra từ trước khi thay đổi dữ liệu; xóa, undo, redo kiểm tra dữ liệu rỗng trước khi thao tác. Menu luôn lặp lại sau khi báo lỗi.

## 6. Vì sao đỉnh Stack nằm ở cuối list?

| Cách cài đặt | `push` | `pop` | Giải thích |
|---|---|---|---|
| Đỉnh ở cuối list | O(1) trung bình | O(1) | `append()` thêm cuối và `pop()` lấy cuối, không cần dời các phần tử khác |
| Đỉnh ở đầu list | O(n) | O(n) | `insert(0, ...)` và `pop(0)` phải dịch chuyển các phần tử còn lại |

Vì vậy đặt đỉnh ở cuối list giúp cả `push` và `pop` có độ phức tạp thời gian O(1) trung bình, phù hợp với cấu trúc Stack.
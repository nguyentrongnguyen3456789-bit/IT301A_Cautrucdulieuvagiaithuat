# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | (điền) | (dán link chia sẻ cuộc trò chuyện của bạn) | (ví dụ: tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py, bo_phien_xong) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[]` trả 0; phiên kwh 1, 2, 3, 4 trả 10 | Đúng yêu cầu, O(n), không sửa đầu vào |
| ai_bo_phien_xong | Loại bỏ, thay bằng `bo_phien_xong` | Phiên A, B, D "xong" + C "dang_sac": trả B và C (đúng phải chỉ C), và `ds_phien` gốc bị sửa còn B, C | Vừa duyệt vừa `remove` nên bỏ sót phiên liền nhau, sửa đầu vào, O(n²) |
| ai_dem_luot | Giữ (ghi rõ giới hạn O(n²)) | `["A","B","A","C","B","A"]` trả `[("A",3),("B",2),("C",1)]`; `[]` trả `[]` | Kết quả đúng và đúng thứ tự xuất hiện; chỉ chậm khi n rất lớn, mà bản O(n) cần dict (C-03 cấm) |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

(Tự ghi từ cuộc trò chuyện thật của bạn: đoạn mã AI gợi ý, lỗi, dữ liệu thử làm lộ lỗi, cách sửa. Nếu AI không sai lần nào, ghi các trường hợp biên bạn đã dùng để kiểm chứng. Có thể dùng chính lỗi của `ai_bo_phien_xong` ở mục 2 làm ví dụ vì đó là mã AI viết sẵn.)

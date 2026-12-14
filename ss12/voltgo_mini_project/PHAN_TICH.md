# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (điền)
- **Lớp:** (điền)
- **Link repository:** (điền)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** (điền)

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue` (ưu tiên, thường), có `head` và `tail` | enqueue O(1), dequeue O(1), kiểm tra trùng O(n) | Vào cuối, ra đầu, đúng thứ tự đến; có `tail` nên thêm cuối không phải duyệt | `list` với `pop(0)`: lấy đầu O(n) vì dồn cả list. Một hàng ưu tiên tuyệt đối: xe thường bị bỏ quên |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai hàng + một biến đếm `_lien_tiep` | goi_xe O(1) | Chỉ cần đếm số xe ưu tiên gọi liên tiếp, không phải duyệt hàng | Gộp một hàng rồi sắp xếp lại: mỗi lần gọi tốn O(n) hoặc hơn |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` | O(n) | Phải tìm node theo giá trị rồi nối lại node trước với node sau | Dùng dict tra cứu nhanh: bị cấm (C-03), và phải đồng bộ thêm khi enqueue/dequeue |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` cho `ds_lich` + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | push/pop O(1); huy_lich, hoan_tac của thao tác huỷ O(n) | Thao tác gần nhất được hoàn tác trước nên đúng kiểu vào sau ra trước; chỉ lưu thao tác, không lưu cả danh sách | Lưu bản sao toàn bộ lịch sau mỗi thao tác: tốn O(n) thời gian và bộ nhớ mỗi lần. Dùng hàng đợi cho hoàn tác: sai thứ tự |
| Danh sách 5 xe vừa gọi (FR-06) | `deque(maxlen=5)` | append O(1), tự bỏ xe cũ nhất | Giữ đúng 5 phần tử mới nhất, không cần tự cắt | `list` rồi `pop(0)` khi quá 5: O(n) mỗi lần. Tự viết cắt đầu: dễ sai, thêm mã |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `bang_gia[1:]` | O(số bậc) | Mỗi bước tính một bậc rồi gọi tiếp với phần kWh còn lại và các bậc còn lại; đúng với mọi bảng giá | Vòng lặp: đề cấm. Viết cứng 3 bậc: sai khi đổi bảng giá |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Có `tail` nên nối node mới vào cuối mà không duyệt. |
| LinkedQueue.dequeue | O(1) | Chỉ đổi `head` sang node kế tiếp. |
| LinkedQueue.roi_hang | O(n) | Phải duyệt từ đầu để tìm node đầu tiên có giá trị cần bỏ. |
| LichSac.huy_lich | O(n) | `in`, `index` và `pop(vi_tri)` trên list đều duyệt hoặc dồn tối đa n phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | `insert(vi_tri, ...)` vào list phải dồn các phần tử phía sau. |
| TramSac.xe_den | O(n) | Kiểm tra xe đã có trong hai hàng phải duyệt cả hai hàng (`to_list`), phần enqueue chỉ O(1). |
| TramSac.goi_xe | O(1) | Chỉ dequeue một hàng và cập nhật biến đếm, `deque.append` là O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
(DÁN bảng in ra từ chức năng 10 trên MÁY CỦA BẠN vào đây, chạy `python main.py`, chọn 10)

```

Nhận xét: khi n gấp đôi, cột `list.pop(0)` tăng khoảng 4 lần vì mỗi lần `pop(0)` dồn O(n) phần tử và phải lấy n lần nên tổng O(n²); hai cột `LinkedQueue` và `deque` tăng khoảng 2 lần vì mỗi lần lấy O(1) nên tổng O(n). `deque` nhanh hơn `LinkedQueue` vì cài bằng C, còn `LinkedQueue` tự cài bằng Python với việc tạo và đổi nhiều đối tượng Node. Với VoltGo nên dùng hàng đợi O(1) (`LinkedQueue`, vì đề yêu cầu tự cài; ngoài đề thì `deque`), không dùng `list.pop(0)`. (Sửa lại các con số theo bảng đo của bạn.)

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt một lần cộng dồn; danh sách rỗng trả 0. Chỉ lỗi `KeyError` nếu phiên thiếu khoá `kwh`, ngoài yêu cầu. |
| ai_bo_phien_xong | Sai | O(n²) | Gọi `remove` trong lúc duyệt chính list đó: bỏ sót phiên "xong" đứng liền nhau (A, B, D xong, C đang sạc, chỉ bỏ A và D, B còn lại); sửa luôn `ds_phien` đầu vào, trái yêu cầu "không làm thay đổi"; và `remove` là O(n) nên tổng O(n²). |
| ai_dem_luot | Đúng kết quả nhưng chậm | O(n²) | Với mỗi biển số lại dựng list `[cap[0] ...]` và gọi `count`, nên n lớn rất chậm (đo: n=5000 khoảng 0,4 s, n=20000 khoảng 6,8 s). Muốn O(n) cần dict, mà dự án cấm dict làm công cụ tra cứu (C-03). |

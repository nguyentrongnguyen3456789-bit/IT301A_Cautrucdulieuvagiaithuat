"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break
        thoat = False
        try:
            if lua_chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so, pin)
                if loai == "uu_tien":
                    print("Đã xếp " + bs + " vào hàng ưu tiên.")
                else:
                    print("Đã xếp " + bs + " vào hàng thường.")
            elif lua_chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print("Mời xe " + bs + " vào trụ sạc.")
            elif lua_chon == "3":
                bien_so = input("Biển số: ")
                if tram.roi_hang(bien_so):
                    print("Xe " + chuan_hoa_bien_so(bien_so) + " đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif lua_chon == "4":
                so_uu_tien, so_thuong = tram.so_xe_cho()
                print("Ưu tiên (" + str(so_uu_tien) + "): " + noi(tram.hang_uu_tien.to_list()))
                print("Thường (" + str(so_thuong) + "): " + noi(tram.hang_thuong.to_list()))
                print("Vừa gọi: " + noi(list(tram.gan_day)))
            elif lua_chon == "5":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print("Đã đặt lịch cho " + bs + ".")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif lua_chon == "6":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bs):
                    print("Đã huỷ lịch của " + bs + ".")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif lua_chon == "7":
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print("Đã hoàn tác thao tác của " + bs + ".")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif lua_chon == "8":
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print("Đã làm lại thao tác của " + bs + ".")
                print("Lịch sạc: " + noi(lich.ds_lich))
            elif lua_chon == "9":
                text = input("Số kWh: ").strip()
                if not (text.isascii() and text.isdigit()):
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                kwh = int(text)
                if kwh < 1 or kwh > 200:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                print("Tiền sạc " + str(kwh) + " kWh: " + dinh_dang_tien(tien_sac(kwh)))
            elif lua_chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in do_goi_het([20000, 40000, 80000]):
                    print(str(n) + " | " + str(ms_list) + " | " + str(ms_linked) + " | " + str(ms_deque))
            elif lua_chon == "0":
                print("Tạm biệt!")
                thoat = True
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as loi:
            print("Lỗi: " + str(loi))
        except EOFError:
            break
        print()
        if thoat:
            break


if __name__ == "__main__":
    main()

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
        chon = input("Chọn chức năng (0-10): ").strip()
        try:
            if chon == "0":
                print("Tạm biệt!")
                break
            elif chon == "1":
                bien_so = input("Nhập biển số xe: ")
                pin = input("Nhập % pin (0-100): ")
                loai, bs = tram.xe_den(bien_so, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")
            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe trong hàng chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")
            elif chon == "3":
                bien_so = input("Nhập biển số xe: ")
                bs = chuan_hoa_bien_so(bien_so)
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")
            elif chon == "4":
                u, t = tram.so_xe_cho()
                print(f"Ưu tiên ({u}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({t}): {noi(tram.hang_thuong.to_list())}")
                print(f"Gần đây: {noi(list(tram.gan_day))}")
            elif chon == "5":
                bien_so = input("Nhập biển số xe: ")
                bs = chuan_hoa_bien_so(bien_so)
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "6":
                bien_so = input("Nhập biển số xe: ")
                bs = chuan_hoa_bien_so(bien_so)
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Không tìm thấy xe trong lịch sạc.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "8":
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "9":
                kwh_text = input("Nhập số kWh: ").strip()
                try:
                    kwh = int(kwh_text)
                except ValueError:
                    raise ValueError("Số kWh phải là số nguyên >= 0")
                if kwh < 0:
                    raise ValueError("Số kWh phải là số nguyên >= 0")
                so_tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(so_tien)}")
            elif chon == "10":
                ket_qua = do_goi_het([1000, 2000, 4000, 8000])
                print(f"{'n':>8} | {'list (ms)':>10} | {'LinkedQueue (ms)':>16} | {'deque (ms)':>10}")
                print("-" * 54)
                for n, ms_list, ms_linked, ms_deque in ket_qua:
                    print(f"{n:>8} | {ms_list:>10} | {ms_linked:>16} | {ms_deque:>10}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except Exception as e:
            print(f"Lỗi: {e}")
        print()


if __name__ == "__main__":
    main()

from chi_tieu import SoChiTieu
import sys

so = SoChiTieu.tu_file("chi_tieu.json")
#print(type(so).__name__)

match sys.argv[1:]:
    case ['them', ngay, so_tien, danh_muc, *ghi_chu]:
        try:
            int(so_tien)
        except ValueError:
            print(f"Loi: So tien phai la so: {so_tien}")
        else:
            try:
                so.them(ngay, int(so_tien), danh_muc, " ".join(ghi_chu))
            except ValueError as e:
                print(f"Loi: {e}")
            else:
                so.luu()
                print(f"Da them #{len(so.khoan)}")
    case ['xem', thang]:
        for dong in so.bao_cao_thang(thang):
            print(dong)
    case ['xoa', id]:
        try:
            int(id)
        except ValueError:
            print(f"Loi: id phai la so: {id}")
        else:
            if not so.xoa(int(id)):
                print(f"Khong co #{id}")
            else:
                so.luu()
                print(f"Da xoa #{id}")
    case _:
        print(f"Lenh: them <ngay> <so_tien> <danh_muc> [ghi chu] | xem <thang> | xoa <id>")



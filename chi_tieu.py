from dataclasses import dataclass, asdict
import json
DANH_MUC = ("an_uong", "di_lai", "hoc_tap", "giai_tri", "khac")

@dataclass
class KhoanChi:
    id: int
    ngay: str
    so_tien: int
    danh_muc: str
    ghi_chu: str = ""

    def __str__(self) -> None:
        return f"#{self.id:<3} {self.ngay}  {self.danh_muc:<9}{self.so_tien:>10,}  {self.ghi_chu}".rstrip()

def ngay_hop_le(ngay: str) -> bool:
    if not len(ngay) == 10:
        return False
    if not len(ngay.split('-')) == 3:
        return False
    year, month, date = ngay.split('-')
    if len(year) == 4 and len(month) == 2 and len(date) == 2:
        if 1 <= int(month) <= 12 and 1 <= int(date) <= 31:
            return True
    return False

class SoChiTieu:
    def __init__(self, duong_dan: str) -> None:
        self.duong_dan = duong_dan
        self.khoan: list["KhoanChi"] = []

    def them(self, ngay: str, so_tien: int, danh_muc: str, ghi_chu: str = "") -> KhoanChi:
        if not ngay_hop_le(ngay):
            raise ValueError(f"Ngay sai: {ngay}")
        if so_tien <= 0:
            raise ValueError(f"So tien phai > 0: {so_tien}")
        if danh_muc not in DANH_MUC:
            raise ValueError(f"Danh muc sai: {danh_muc}")
        id_max = 1 if not self.khoan else max([p.id for p in self.khoan])+1
        self.khoan.append(KhoanChi(id_max, ngay, so_tien, danh_muc, ghi_chu.strip()))
        return self.khoan[-1]

    def __len__(self) -> int:
        return len(self.khoan)

    def xoa(self, id: int) -> bool:
        if id in [p.id for p in self.khoan]:
            self.khoan.pop(id-1)
            return True
        return False

    def loc_thang(self, thang: str) -> list[KhoanChi]:
        khoan_trong_thang = list()
        for khoan in self.khoan:
            if khoan.ngay.startswith(thang + "-"):
                khoan_trong_thang.append(khoan)
        return sorted(khoan_trong_thang, key = lambda x: (x.ngay.split('-')[2], x.id))

    def tong_theo_danh_muc(self, thang: str) -> dict[str, int]:
        tong = dict()
        for khoan in self.loc_thang(thang):
            if khoan.danh_muc in DANH_MUC:
                tong[khoan.danh_muc] = tong.get(khoan.danh_muc, 0) + khoan.so_tien
        ds_sap_xep = sorted(tong.items(), key = lambda x: (-x[1], x[0]))
        return {danh_muc: so_tien for danh_muc, so_tien in ds_sap_xep}

    def bao_cao_thang(self, thang: str) -> list[str]:
        res = list()
        if not self.loc_thang(thang):
            res.append(f"Thang {thang}: chua co khoan chi")
            return res
        res.append(f"== Thang {thang}: {len(self.loc_thang(thang))} khoan ==")
        for khoan in self.loc_thang(thang):
            res.append(str(khoan))
        res.append("-- Theo danh muc --")
        for danh_muc, tien in self.tong_theo_danh_muc(thang).items():
            res.append(f"{danh_muc:<9}{tien:>12,}")
        res.append(f"{'TONG':<9}{sum(self.tong_theo_danh_muc(thang).values()):>12,}")
        return res

    def luu(self) -> None:
        with open(self.duong_dan, "w", encoding="utf-8") as f:
            json.dump([asdict(khoan) for khoan in self.khoan], f, indent=2, ensure_ascii=False)

    @classmethod
    def tu_file(cls, duong_dan: str) -> "SoChiTieu":
        try:
            with open(duong_dan, encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            return cls(duong_dan)
        except json.JSONDecodeError:
            raise ValueError(f"File hong: {duong_dan}")
        else:
            res = cls(duong_dan)
            for khoan_chi in data:
                res.khoan.append(KhoanChi(**khoan_chi))
            return res

# if __name__ == "__main__":
#     so = SoChiTieu("thu.json")
#     print(so.them("2026-12-01", 45_000, "an_uong", "  Pho bo "))
#     print(so.them("2026-12-01", 12_000, "di_lai"))
#     for ngay, tien, dm in [("2026-12-1", 5, "khac"), ("2026-12-31", 0, "khac"), ("2026-12-31", 5, "mua_sam")]:
#         try:
#             so.them(ngay, tien, dm)
#         except ValueError as e:
#             print("Loi:", e)
#     print(len(so), so.khoan[0].ghi_chu == "Pho bo")

if __name__ == "__main__":
    so = SoChiTieu("thu.json")
    for ngay, tien, dm, gc in [
        ("2026-12-01", 45_000, "an_uong", "Pho bo"),
        ("2026-12-01", 12_000, "di_lai", "Xe buyt"),
        ("2026-11-30", 150_000, "hoc_tap", "Sach Python"),
        ("2026-12-03", 250_000, "hoc_tap", "Khoa hoc Udemy"),
        ("2026-12-02", 30_000, "an_uong", ""),
        ("2026-12-05", 80_000, "giai_tri", "Xem phim"),
        ("2026-12-05", 2_000, "khac", "Gui xe"),
    ]:
        so.them(ngay, tien, dm, gc)
    print(so.xoa(7), so.xoa(7), len(so))
    print([k.id for k in so.loc_thang("2026-12")])
    print(so.tong_theo_danh_muc("2026-12"))
    for dong in so.bao_cao_thang("2026-12") + so.bao_cao_thang("2026-10"):
        print(dong)
    so.luu()
    so2 = SoChiTieu.tu_file("thu.json")
    print(len(so2), so2.khoan == so.khoan, type(so2.khoan[0]).__name__)
    print(len(SoChiTieu.tu_file("khong_co.json")))
    with open("hong.json", "w", encoding="utf-8") as f:
        f.write('[{"id": 1,')
    try:
        SoChiTieu.tu_file("hong.json")
    except ValueError as e:
        print("Loi:", e)

    




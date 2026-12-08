from dataclasses import dataclass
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

if __name__ == "__main__":
    so = SoChiTieu("thu.json")
    print(so.them("2026-12-01", 45_000, "an_uong", "  Pho bo "))
    print(so.them("2026-12-01", 12_000, "di_lai"))
    for ngay, tien, dm in [("2026-12-1", 5, "khac"), ("2026-12-31", 0, "khac"), ("2026-12-31", 5, "mua_sam")]:
        try:
            so.them(ngay, tien, dm)
        except ValueError as e:
            print("Loi:", e)
    print(len(so), so.khoan[0].ghi_chu == "Pho bo")
    




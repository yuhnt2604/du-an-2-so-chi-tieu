# Sổ Chi Tiêu

Chương trình dòng lệnh giúp ghi lại, thêm, xoá, tổng hợp thành các khoản chi trong tháng, tính tổng các khoản chi trong tháng. Chương trình dùng để quản lý chi tiêu và xem lại, kiểm tra các khoản chi trong tháng với vai trò là sổ chi tiêu điện tử.

## Cách chạy
Cần Python 3.10 trở lên.
```
py main.py them 2026-12-01 45000 an_uong Pho bo     # thêm một khoản chi mới vào sổ chi tiêu
py main.py xem 2026-12                 # xem tháng 12-2026 đã có các khoản chi tiêu nào
py main.py xoa 7               # xóa khoản chi thứ 7 trong sổ chi tiêu
```

## Cấu trúc
- `main.py`: đọc lệnh từ `sys.argv` và gọi phương thức tương ứng.
- `chi_tieu.py`: class `KhoanChi` và `SoChiTieu`, lo phần lưu và đọc file `chi_tieu.json`.

## Kiến thức đã dùng
- OOP: class `SoChiTieu` gom dữ liệu và các thao tác vào một chỗ.
- dataclass: `KhoanChi` có `id`, `ngay`, `so_tien`, `danh_muc`, `ghi_chu` không cần tự viết `__init__`.
- json: lưu danh sách ra `chi_tieu.json`, đọc lại khi khởi động.
- match-case: chọn lệnh `them` / `xem` / `xoa` trong `main.py`.
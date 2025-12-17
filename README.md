# ShutdownTimerTool - Công cụ hẹn giờ tắt máy

<u>Version:</u> 1.0.0  
<u>Author:</u> ThanhRòm  
<u>Release Date:</u> 2025-12-16

## 📋**GIỚI THIỆU**

ShutdownTimerTool là ứng dụng hẹn giờ tắt máy với giao diện đồ họa, hỗ trợ thu nhỏ vào **System Tray**. Có cửa sổ xác nhận 30 giây trước khi tắt máy để tránh mất dữ liệu.

## ✨**TÍNH NĂNG**

### <u>Tính năng chính:</u>

- ⏱️ **Đếm ngược trực quan** - Hiển thị giờ:phút:giây
- 🔔 **System Tray** - Thu nhỏ vào khay hệ thống khi nhấn X
- ✅ **Xác nhận trước khi tắt** - 30 giây để hủy bỏ
- 🌐 **Cross-platform** - Hỗ trợ Windows, Linux, macOS
- ❌ **Hủy lệnh** - Hủy hẹn giờ bất cứ lúc nào

## 📚**HƯỚNG DẪN**

### <u>Yêu cầu hệ thống</u>

- **Python:** 3.7 trở lên
- **Hệ điều hành:** Windows, macOS, Linux

### <u>Thư viện sử dụng</u>

- **tkinter:** GUI framework (có sẵn trong Python)
- **pystray:** System Tray icon
- **Pillow:** Tạo icon

### <u>Cài đặt</u>

```bash
pip install pystray pillow
```

### <u>Chạy ứng dụng</u>

```bash
python main.py
```

### <u>Sử dụng</u>

1. Nhập thời gian hẹn (giờ, phút, giây)
2. Nhấn "Hẹn Giờ Tắt Máy"
3. Đếm ngược hiển thị trên màn hình
4. Khi hết giờ, cửa sổ xác nhận hiện lên (30 giây)
5. Chọn "Tắt Máy Ngay" hoặc "Hủy Bỏ"

### <u>System Tray</u>

- Nhấn **X** để thu nhỏ vào khay hệ thống (không thoát)
- Click icon để hiện lại cửa sổ
- Right-click → "Thoát" để đóng hoàn toàn

## **KIẾN TRÚC**

```
ShutdownTimerTool/
├── main.py          # File chính chứa toàn bộ logic
└── README.md        # Tài liệu này
```

### <u>Các hàm chính</u>

| Hàm | Mô tả |
|-----|-------|
| `get_os_force_shutdown_cmd()` | Lấy lệnh tắt máy theo OS |
| `get_os_cancel_cmd()` | Lấy lệnh hủy tắt máy theo OS |
| `update_main_countdown()` | Cập nhật đếm ngược chính |
| `show_confirmation_dialog()` | Hiển thị cửa sổ xác nhận |
| `hide_window()` | Thu nhỏ vào System Tray |

## **LỊCH SỬ PHÁT TRIỂN**

### **Version 1.0.0** - Initial Release by ThanhRòm (2025-12-16)

<details>
  <summary>CORE</summary>

- Giao diện đếm ngược cơ bản
- Hỗ trợ Windows/Linux/macOS
</details>

---
<details>
  <summary>CONFIRMATION</summary>

- Thêm cửa sổ xác nhận trước khi tắt
- Đếm ngược 30 giây trong cửa sổ xác nhận
- Nút "Hủy Bỏ" để hủy lệnh
</details>

---
<details>
  <summary>SYSTEM TRAY</summary>

- Thu nhỏ vào System Tray khi nhấn X
- Icon tự tạo bằng Pillow
- Menu context: Hiển thị / Thoát
</details>

## **LỆNH SHUTDOWN THEO OS**

| OS | Lệnh tắt máy | Lệnh hủy |
|----|--------------|----------|
| Windows | `shutdown -s -f -t 0` | `shutdown -a` |
| Linux/macOS | `shutdown -h now` | `shutdown -c` |

## **BẢN QUYỀN**

© 2025 ThanhRòm.

Phần mềm được phát triển cho mục đích học tập và hỗ trợ công việc cá nhân.

## **LIÊN HỆ**

*Made with ❤️ by ThanhRòm*
- GitHub: [thanhlehoang0107](https://github.com/thanhlehoang0107)
- Email: thanh.lehoang0107@gmail.com

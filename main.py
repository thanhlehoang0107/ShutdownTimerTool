import tkinter as tk
from tkinter import messagebox
import os
import platform
import threading  ### MỚI: Cần cho việc chạy icon ở luồng riêng
from PIL import Image, ImageDraw ### MỚI: Dùng để tạo icon
import pystray
# ========== CẤU HÌNH HIỂN THỊ THÔNG BÁO KHỞI ĐỘNG ==========
SHOW_STARTUP_INFO = True  # Đặt False để tắt thông báo

APP_INFO = {
    "name": "ShutdownTimerTool v1.0.0",
    "description": "Hẹn giờ tắt máy với System Tray",
    "features": [
        "Đếm ngược hẹn giờ",
        "System Tray icon",
        "Xác nhận trước khi tắt",
        "Cross-platform"
    ],
    "author": "ThanhRòm"
}

def show_startup_info(parent=None):
    """
    Hiển thị hộp thoại giới thiệu ứng dụng khi khởi động.
    Nếu có parent, dialog sẽ căn giữa trên parent.
    """
    if not SHOW_STARTUP_INFO:
        return
    
    msg = f"📁 {APP_INFO['name']}\n\n"
    msg += f"📝 {APP_INFO['description']}\n\n"
    msg += "✨ Tính năng:\n"
    for f in APP_INFO['features']:
        msg += f"  • {f}\n"
    msg += f"\n👤 Tác giả: {APP_INFO['author']}"
    
    if parent:
        dialog = tk.Toplevel(parent)
        dialog.title("Giới thiệu ứng dụng")
        dialog.transient(parent)
        dialog.grab_set()
        dialog.resizable(False, False)
        
        frame = tk.Frame(dialog, padx=20, pady=20)
        frame.pack(fill=tk.BOTH, expand=True)
        tk.Label(frame, text=msg, justify=tk.LEFT, font=("Segoe UI", 10)).pack(pady=10)
        tk.Button(frame, text="OK", command=dialog.destroy, width=15).pack(pady=10)
        
        dialog.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (dialog.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        dialog.wait_window()
    else:
        messagebox.showinfo("Giới thiệu ứng dụng", msg)
# ============================================================

# --- Terminal (macOS/Linux) hoặc Command Prompt (Windows) và gõ lệnh sau: pip install pystray pillow

# --- Biến toàn cục ---
main_timer_id = None
confirmation_timer_id = None
confirmation_window = None
tray_icon = None ### MỚI: Biến để lưu trữ icon trên tray

# --- Các hàm xử lý Hệ điều hành (Giữ nguyên) ---

CURRENT_OS = platform.system()

def get_os_force_shutdown_cmd():
    if CURRENT_OS == "Windows":
        return "shutdown -s -f -t 0"
    elif CURRENT_OS == "Linux" or CURRENT_OS == "Darwin":
        return "shutdown -h now"
    return None

def get_os_cancel_cmd():
    if CURRENT_OS == "Windows":
        return "shutdown -a"
    elif CURRENT_OS == "Linux" or CURRENT_OS == "Darwin":
        return "shutdown -c"
    return None

# --- Các hàm xử lý tắt máy (Giữ nguyên) ---

def execute_force_shutdown():
    cmd = get_os_force_shutdown_cmd()
    if cmd:
        status_label.config(text="Đang tắt máy...", fg="red")
        os.system(cmd)
    else:
        messagebox.showerror("Lỗi", f"Hệ điều hành {CURRENT_OS} không được hỗ trợ.")

def execute_final_cancel():
    global main_timer_id, confirmation_timer_id, confirmation_window
    
    if main_timer_id:
        window.after_cancel(main_timer_id)
        main_timer_id = None
        
    if confirmation_timer_id:
        window.after_cancel(confirmation_timer_id)
        confirmation_timer_id = None
        
    if confirmation_window:
        confirmation_window.destroy()
        confirmation_window = None
        
    cmd = get_os_cancel_cmd()
    if cmd:
        os.system(cmd)
        
    countdown_label.config(text="00:00:00")
    status_label.config(text="Đã hủy hẹn giờ tắt máy.", fg="black")

# --- Các hàm đếm ngược (Giữ nguyên) ---

def update_main_countdown(remaining_seconds):
    global main_timer_id
    if remaining_seconds < 0:
        countdown_label.config(text="00:00:00")
        status_label.config(text="Hết giờ! Vui lòng xác nhận.", fg="blue")
        main_timer_id = None
        show_confirmation_dialog()
        return
    hours = remaining_seconds // 3600
    minutes = (remaining_seconds % 3600) // 60
    seconds = remaining_seconds % 60
    time_string = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    countdown_label.config(text=time_string)
    main_timer_id = window.after(1000, update_main_countdown, remaining_seconds - 1)

def update_confirmation_countdown(seconds_left, dialog, label):
    global confirmation_timer_id
    if seconds_left < 0:
        dialog.destroy()
        confirmation_timer_id = None
        execute_force_shutdown()
        return
    label.config(text=f"Tự động tắt máy sau: {seconds_left} giây")
    confirmation_timer_id = window.after(1000, update_confirmation_countdown, 
                                          seconds_left - 1, dialog, label)

# --- Hàm xử lý chính (Giữ nguyên) ---

def start_shutdown_timer():
    global main_timer_id
    execute_final_cancel()
    try:
        h = int(hour_spinbox.get())
        m = int(minute_spinbox.get())
        s = int(second_spinbox.get())
        total_seconds = (h * 3600) + (m * 60) + s
        if total_seconds <= 0:
            messagebox.showwarning("Thời gian không hợp lệ", "Vui lòng nhập thời gian lớn hơn 0.")
            return
        status_label.config(text=f"Đã hẹn giờ. Tắt sau: {h}h {m}m {s}s", fg="blue")
        update_main_countdown(total_seconds)
    except ValueError:
        messagebox.showerror("Lỗi", "Vui lòng chỉ nhập số vào các ô thời gian.")

def show_confirmation_dialog():
    global confirmation_timer_id, confirmation_window
    
    confirm_win = tk.Toplevel(window)
    confirm_win.title("Xác nhận Tắt Máy")
    confirm_win.geometry("350x200")
    confirm_win.attributes('-topmost', True)
    confirmation_window = confirm_win
    confirm_win.grab_set()
    
    tk.Label(confirm_win, text="HẾT GIỜ!", 
             font=("Arial", 16, "bold"), fg="red").pack(pady=10)
    tk.Label(confirm_win, text="Bạn có muốn tắt máy không?", 
             font=("Arial", 12)).pack(pady=5)
    
    confirm_countdown_label = tk.Label(confirm_win, font=("Arial", 12, "bold"))
    confirm_countdown_label.pack(pady=10)
    
    btn_frame = tk.Frame(confirm_win)
    btn_frame.pack(pady=10)

    def on_confirm_shutdown():
        global confirmation_timer_id
        if confirmation_timer_id:
            window.after_cancel(confirmation_timer_id)
            confirmation_timer_id = None
        confirm_win.destroy()
        execute_force_shutdown()

    def on_cancel_shutdown():
        execute_final_cancel()

    confirm_win.protocol("WM_DELETE_WINDOW", on_cancel_shutdown)
    
    tk.Button(btn_frame, text="Tắt Máy Ngay", 
              font=("Arial", 12, "bold"), 
              bg="#f44336", fg="white", 
              command=on_confirm_shutdown).pack(side=tk.LEFT, padx=10, ipady=5)
              
    tk.Button(btn_frame, text="Hủy Bỏ", 
              font=("Arial", 12), 
              command=on_cancel_shutdown).pack(side=tk.RIGHT, padx=10, ipady=5)

    update_confirmation_countdown(30, confirm_win, confirm_countdown_label)

# --- ### MỚI: CÁC HÀM XỬ LÝ SYSTEM TRAY ### ---

def create_icon_image():
    """
    Tạo một icon đơn giản (hình vuông đỏ) trong bộ nhớ.
    Bạn có thể thay thế bằng 'Image.open("ten_file_icon.png")' nếu có file.
    """
    width = 64
    height = 64
    # Tạo ảnh màu đỏ
    image = Image.new('RGB', (width, height), '#f44336') 
    # Bạn có thể vẽ thêm nếu muốn, ví dụ:
    # dc = ImageDraw.Draw(image)
    # dc.text((10,10), "SHT", fill="white")
    return image

def show_window():
    """Hiện lại cửa sổ chính từ system tray."""
    global tray_icon
    # Dừng icon (nó sẽ tự động bị ẩn)
    if tray_icon:
        tray_icon.stop()
    # Hiện lại cửa sổ tkinter
    window.deiconify()
    window.lift()
    window.focus_force()

def quit_app():
    """Hàm thoát ứng dụng HOÀN TOÀN (từ menu của tray)."""
    global tray_icon
    
    # 1. Hủy tất cả các bộ đếm ngược
    execute_final_cancel()
    
    # 2. Dừng icon tray (nếu nó đang chạy)
    if tray_icon:
        tray_icon.stop()
        
    # 3. Phá hủy cửa sổ chính (thoát chương trình)
    window.destroy()

def hide_window():
    """
    Hàm này được gọi khi nhấn nút 'X' của cửa sổ chính.
    Nó sẽ ẩn cửa sổ và hiển thị icon ở system tray.
    """
    global tray_icon
    
    # 1. Ẩn cửa sổ tkinter
    window.withdraw()
    
    # 2. Cập nhật trạng thái
    status_label.config(text="Đã thu nhỏ vào khay hệ thống.", fg="green")
    
    # 3. Tạo icon và menu cho system tray
    image = create_icon_image()
    menu = (pystray.MenuItem('Hiện Cửa Sổ', show_window, default=True),
            pystray.MenuItem('Thoát', quit_app))
    
    # 4. Tạo đối tượng icon
    tray_icon = pystray.Icon("ShutdownTimer", image, "Hẹn Giờ Tắt Máy", menu)

    # 5. Chạy icon.
    #    Lưu ý: tray_icon.run() là một vòng lặp (blocking).
    #    Nó sẽ chạy ở đây cho đến khi 'show_window' hoặc 'quit_app'
    #    được gọi (chúng sẽ gọi tray_icon.stop()).
    #    Chúng ta không cần chạy nó trong thread riêng vì 
    #    vòng lặp tkinter (mainloop) đã bị ẩn.
    tray_icon.run()

# --- Cài đặt Giao diện (GUI) CHÍNH ---
window = tk.Tk()
window.title("Chương trình Hẹn Giờ Tắt Máy (v3 - Tray)")
window.geometry("450x350")
window.resizable(False, False)

# (Các thành phần GUI giữ nguyên)
input_frame = tk.Frame(window)
input_frame.pack(pady=20)
tk.Label(input_frame, text="Giờ:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
hour_spinbox = tk.Spinbox(input_frame, from_=0, to=99, width=4, font=("Arial", 14))
hour_spinbox.pack(side=tk.LEFT)
tk.Label(input_frame, text="Phút:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
minute_spinbox = tk.Spinbox(input_frame, from_=0, to=59, width=4, font=("Arial", 14))
minute_spinbox.pack(side=tk.LEFT)
tk.Label(input_frame, text="Giây:", font=("Arial", 14)).pack(side=tk.LEFT, padx=5)
second_spinbox = tk.Spinbox(input_frame, from_=0, to=59, width=4, font=("Arial", 14))
second_spinbox.pack(side=tk.LEFT)

countdown_label = tk.Label(window, text="00:00:00", font=("Helvetica", 60, "bold"))
countdown_label.pack(pady=10)

status_label = tk.Label(window, text="Nhập thời gian và nhấn 'Hẹn Giờ'", font=("Arial", 12))
status_label.pack(pady=10)

button_frame = tk.Frame(window)
button_frame.pack(pady=20)

start_button = tk.Button(button_frame, text="Hẹn Giờ Tắt Máy", 
                         font=("Arial", 14, "bold"), 
                         command=start_shutdown_timer, 
                         bg="#4CAF50", fg="white")
start_button.pack(side=tk.LEFT, padx=15, ipady=5)

cancel_button = tk.Button(button_frame, text="Hủy Lệnh", 
                          font=("Arial", 14, "bold"), 
                          command=execute_final_cancel, 
                          bg="#f44336", fg="white")
cancel_button.pack(side=tk.RIGHT, padx=15, ipady=5)

# --- ### THAY ĐỔI: CHẶN NÚT 'X' ### ---
# Thay vì gọi hàm thoát, chúng ta gọi hàm 'hide_window'
window.protocol("WM_DELETE_WINDOW", hide_window)

# Hiển thị thông báo khởi động sau khi UI tải xong
window.after(100, lambda: show_startup_info(window))

# Chạy vòng lặp chính của tkinter
window.mainloop()

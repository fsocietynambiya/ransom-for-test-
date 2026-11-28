import tkinter as tk
import sys
import subprocess
import platform
import ctypes

def get_display_message():
    return "hacked by nambiya"

def is_admin():
    if sys.platform == "win32":
        try:
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except Exception:
            return False
    return True

def lock_screen():
    root = tk.Tk()
    root.attributes('-fullscreen', True)
    root.attributes('-topmost', True)
    root.configure(bg='black')

    # İmleci gizle
    root.config(cursor="none")

    # Test sırasında ESC ile kapatmak için (istersen silebilirsin)
    root.bind('<Escape>', lambda e: root.destroy())

    msg = get_display_message()
    label = tk.Label(root, text=msg, font=("Courier", 24, "bold"), fg="red", bg="black")
    label.pack(expand=True)

    # Kapatma tuşunu engelle
    root.protocol("WM_DELETE_WINDOW", lambda: None)

    system = platform.system()
    if system == "Windows":
        try:
            root.attributes('-topmost', True)
            subprocess.run(['taskkill', '/FI', 'WINDOWTITLE eq nambiya*'], check=False)
        except Exception:
            pass

    root.mainloop()

if __name__ == "__main__":
    if sys.platform == "win32" and not is_admin():
        print("Yönetici olarak çalışmıyor, temel arayüzle devam ediliyor...")

    print("Initiating Nambiya Lock...")
    lock_screen()
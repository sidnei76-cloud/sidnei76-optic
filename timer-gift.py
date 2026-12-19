import tkinter as tk
from tkinter import simpledialog, messagebox
import time
import threading

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False


class TimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Таймер")
        self.root.geometry("340x220")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f5f5")

        self.label = tk.Label(
            root, text="Выберите время",
            font=("Segoe UI", 22, "bold"),
            bg="#f5f5f5", fg="#333333"
        )
        self.label.pack(pady=25)

        frame = tk.Frame(root, bg="#f5f5f5")
        frame.pack()

        btn_style = {"width": 9, "font": ("Segoe UI", 10), "relief": "flat",
                     "bg": "#4a90d9", "fg": "white", "activebackground": "#357abd"}

        tk.Button(frame, text="20 сек", command=lambda: self.start(20), **btn_style).pack(side="left", padx=4)
        tk.Button(frame, text="1 мин", command=lambda: self.start(60), **btn_style).pack(side="left", padx=4)
        tk.Button(frame, text="Другое", command=self.custom, **btn_style).pack(side="left", padx=4)

        self.remaining = 0
        self.running = False

    def custom(self):
        if self.running:
            return
        val = simpledialog.askinteger(
            "Таймер", "Введите количество секунд:",
            minvalue=1, maxvalue=86400, parent=self.root
        )
        if val:
            self.start(val)

    def start(self, seconds):
        if self.running:
            return
        self.running = True
        self.remaining = seconds
        threading.Thread(target=self.countdown, daemon=True).start()

    def countdown(self):
        while self.remaining > 0:
            mins, secs = divmod(self.remaining, 60)
            self.label.config(text=f"{mins:02d}:{secs:02d}")
            time.sleep(1)
            self.remaining -= 1

        self.label.config(text="Готово!")
        self.running = False

        if HAS_WINSOUND:
            try:
                for _ in range(3):
                    winsound.Beep(1000, 300)
                    time.sleep(0.2)
            except Exception:
                pass

        messagebox.showinfo("Таймер", "Время вышло!", parent=self.root)


if __name__ == "__main__":
    root = tk.Tk()
    TimerApp(root)
    root.mainloop()

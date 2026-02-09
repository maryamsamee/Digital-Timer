import tkinter as tk
from tkinter import font
from PIL import Image, ImageTk
import os

class TimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("تایمر من")
        self.root.geometry("800x800")
        self.root.configure(bg="#f0f0f0")

        self.running = False
        self.time = 0

        # فونت بولد و ایتالیک
        self.timer_font = font.Font(family="Helvetica", size=32, weight="bold", slant="italic")

        # مسیر عکس
        image_path = "images/device.jpg"
        if os.path.exists(image_path):
            self.device_image = Image.open(image_path)
            self.device_image = self.device_image.resize((500, 600))
            self.device_photo = ImageTk.PhotoImage(self.device_image)
            self.device_label = tk.Label(root, image=self.device_photo, bg="#f0f0f0")
        else:
            # اگه عکس نبود، کادر سفید ساده
            self.device_label = tk.Label(root, bg="white", width=40, height=12, bd=2, relief="solid")

        self.device_label.place(relx=0.5, rely=0.6, anchor="center")

        # تایمر وسط دستگاه/کادر
        self.label = tk.Label(root, text="00:00:00", font=self.timer_font, bg="#ffffff", fg="black")
        self.label.place(relx=0.49, rely=0.63, anchor="center")

        # دکمه‌ها
        self.start_button = tk.Button(root, text="● Start", bg="red", fg="white", font=("Helvetica", 12, "bold"),
                                      command=self.start, width=8, height=2, bd=0)
        self.start_button.place(relx=0.2, rely=0.1, anchor="center")

        self.stop_button = tk.Button(root, text="● Stop", bg="red", fg="white", font=("Helvetica", 12, "bold"),
                                     command=self.stop, width=8, height=2, bd=0)
        self.stop_button.place(relx=0.5, rely=0.1, anchor="center")

        self.reset_button = tk.Button(root, text="● Reset", bg="red", fg="white", font=("Helvetica", 12, "bold"),
                                      command=self.reset, width=8, height=2, bd=0)
        self.reset_button.place(relx=0.8, rely=0.1, anchor="center")

    def update_timer(self):
        if self.running:
            self.time += 1
            hours = self.time // 3600
            minutes = (self.time % 3600) // 60
            seconds = self.time % 60
            self.label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")
            self.root.after(1000, self.update_timer)

    def start(self):
        if not self.running:
            self.running = True
            self.update_timer()

    def stop(self):
        self.running = False

    def reset(self):
        self.running = False
        self.time = 0
        self.label.config(text="00:00:00")


if __name__ == "__main__":
    root = tk.Tk()
    app = TimerApp(root)
    root.mainloop()

import tkinter as tk
from datetime import datetime


class ClockPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg="#111827")

        self.clock = tk.Label(
            self,
            text="00:00:00",
            font=("Consolas", 54, "bold"),
            fg="#00FF99",
            bg="#111827"
        )
        self.clock.pack(pady=40)

        self.date = tk.Label(
            self,
            font=("Arial", 18),
            fg="white",
            bg="#111827"
        )
        self.date.pack()

        self.update_clock()

    def update_clock(self):
        now = datetime.now()

        self.clock.config(text=now.strftime("%H:%M:%S"))
        self.date.config(text=now.strftime("%A, %d %B %Y"))

        self.after(1000, self.update_clock)
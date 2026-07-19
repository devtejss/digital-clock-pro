import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import pygame

pygame.mixer.init()


class AlarmPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg="#111827")

        self.alarm_time = ""

        title = tk.Label(
            self,
            text="Alarm",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#111827"
        )
        title.pack(pady=20)

        picker = tk.Frame(self, bg="#111827")
        picker.pack()

        self.hour = ttk.Spinbox(
            picker,
            from_=0,
            to=23,
            width=4,
            format="%02.0f"
        )
        self.hour.pack(side="left", padx=5)

        self.minute = ttk.Spinbox(
            picker,
            from_=0,
            to=59,
            width=4,
            format="%02.0f"
        )
        self.minute.pack(side="left", padx=5)

        self.second = ttk.Spinbox(
            picker,
            from_=0,
            to=59,
            width=4,
            format="%02.0f"
        )
        self.second.pack(side="left", padx=5)

        tk.Button(
            self,
            text="Set Alarm",
            command=self.set_alarm
        ).pack(pady=20)

        self.current_alarm = tk.Label(
            self,
            text="No Alarm Set",
            fg="white",
            bg="#111827",
            font=("Arial", 14)
        )
        self.current_alarm.pack()

        self.status = tk.Label(
            self,
            text="🟢 Waiting",
            fg="lime",
            bg="#111827",
            font=("Arial", 12)
        )
        self.status.pack(pady=10)

        self.check_alarm()

    def set_alarm(self):
        self.alarm_time = (
            f"{int(self.hour.get()):02}:"
            f"{int(self.minute.get()):02}:"
            f"{int(self.second.get()):02}"
        )

        self.current_alarm.config(
            text=f"Alarm: {self.alarm_time}"
        )

        messagebox.showinfo(
            "Alarm",
            "Alarm Set Successfully!"
        )

    def check_alarm(self):

        current = datetime.now().strftime("%H:%M:%S")

        if self.alarm_time == current:

            self.status.config(
                text="🔴 Ringing",
                fg="red"
            )

            pygame.mixer.music.load("alarm.mp3")
            pygame.mixer.music.play()

            messagebox.showwarning(
                "Alarm",
                "Wake Up!"
            )

            pygame.mixer.music.stop()

            self.status.config(
                text="🟢 Waiting",
                fg="lime"
            )

            self.alarm_time = ""

        self.after(1000, self.check_alarm)
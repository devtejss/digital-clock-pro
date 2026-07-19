import tkinter as tk

from clock_page import ClockPage
from alarm_page import AlarmPage
from stopwatch_page import StopwatchPage


class DigitalClockApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Digital Clock Pro")
        self.root.geometry("700x550")
        self.root.configure(bg="#111827")
        self.root.resizable(False, False)

        # ---------- Title ----------
        title = tk.Label(
            root,
            text="DIGITAL CLOCK PRO",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#111827"
        )
        title.pack(pady=15)

        # ---------- Container ----------
        self.container = tk.Frame(root, bg="#111827")
        self.container.pack(expand=True, fill="both")

        # ---------- Pages ----------
        self.pages = {
            "clock": ClockPage(self.container),
            "alarm": AlarmPage(self.container),
            "stopwatch": StopwatchPage(self.container)
        }

        for page in self.pages.values():
            page.place(relwidth=1, relheight=1)

        self.show_page("clock")

        # ---------- Footer ----------
        footer = tk.Frame(root, bg="#1F2937", height=55)
        footer.pack(fill="x", side="bottom")

        tk.Button(
            footer,
            text="🏠 Clock",
            command=lambda: self.show_page("clock")
        ).pack(side="left", expand=True, fill="both")

        tk.Button(
            footer,
            text="⏰ Alarm",
            command=lambda: self.show_page("alarm")
        ).pack(side="left", expand=True, fill="both")

        tk.Button(
            footer,
            text="⏱ Stopwatch",
            command=lambda: self.show_page("stopwatch")
        ).pack(side="left", expand=True, fill="both")

    def show_page(self, name):
        self.pages[name].tkraise()


root = tk.Tk()
app = DigitalClockApp(root)
root.mainloop()
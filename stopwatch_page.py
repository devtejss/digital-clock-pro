import tkinter as tk


class StopwatchPage(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg="#111827")

        self.running = False
        self.seconds = 0

        title = tk.Label(
            self,
            text="Stopwatch",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#111827"
        )
        title.pack(pady=20)

        self.time_label = tk.Label(
            self,
            text="00:00:00",
            font=("Consolas", 48, "bold"),
            fg="#00FF99",
            bg="#111827"
        )
        self.time_label.pack(pady=30)

        button_frame = tk.Frame(self, bg="#111827")
        button_frame.pack(pady=20)

        tk.Button(
            button_frame,
            text="▶ Start",
            width=12,
            bg="#22C55E",
            fg="white",
            command=self.start
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="⏸ Stop",
            width=12,
            bg="#F59E0B",
            fg="white",
            command=self.stop
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            button_frame,
            text="🔄 Reset",
            width=12,
            bg="#EF4444",
            fg="white",
            command=self.reset
        ).grid(row=0, column=2, padx=10)

    def update_stopwatch(self):
        if self.running:
            self.seconds += 1

            hrs = self.seconds // 3600
            mins = (self.seconds % 3600) // 60
            secs = self.seconds % 60

            self.time_label.config(
                text=f"{hrs:02}:{mins:02}:{secs:02}"
            )

            self.after(1000, self.update_stopwatch)

    def start(self):
        if not self.running:
            self.running = True
            self.update_stopwatch()

    def stop(self):
        self.running = False

    def reset(self):
        self.running = False
        self.seconds = 0
        self.time_label.config(text="00:00:00")
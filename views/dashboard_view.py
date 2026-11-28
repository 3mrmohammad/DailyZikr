
import tkinter as tk

BG = "#073D31"
CARD = "#FFFDF6"
GREEN = "#27845D"
DARK = "#123D32"
MUTED = "#718078"
PALE = "#E5EBDD"
GOLD = "#D6A83F"
FONT = "Segoe UI"


class DashboardView(tk.Frame):
    def __init__(self, master, on_navigate=None, user_data=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_navigate = on_navigate
        self.user_data = user_data if user_data is not None else {
            "name": "Guest", "score": 0, "streak": 0,
            "completed_today": 0, "daily_goal": 100
        }
        self._build()

    def _build(self):
        self.columnconfigure((0, 1), weight=1)
        name = self.user_data.get("name", "Guest")
        tk.Label(self, text=f"Good morning, {name}!", bg=BG, fg=CARD,
                 font=(FONT, 24, "bold")).grid(row=0, column=0, columnspan=2,
                                               sticky="w", padx=28, pady=(28, 4))
        tk.Label(self, text="Remember • Earn • Stay consistent",
                 bg=BG, fg="#C7D8CE", font=(FONT, 11)).grid(
                     row=1, column=0, columnspan=2, sticky="w", padx=30, pady=(0, 20))

        self._stat(2, 0, "★", "Total Points",
                   self.user_data.get("score", 0), GOLD)
        self._stat(2, 1, "🔥", "Day Streak",
                   self.user_data.get("streak", 0), GREEN)
        self._stat(3, 0, "✓", "Azkar Completed",
                   self.user_data.get("completed_today", 0), GREEN)
        self._stat(3, 1, "◎", "Daily Goal",
                   self.user_data.get("daily_goal", 100), GOLD)

        panel = tk.Frame(self, bg=CARD, highlightthickness=1,
                         highlightbackground="#D8D1C1")
        panel.grid(row=4, column=0, columnspan=2,
                   sticky="ew", padx=28, pady=20)
        tk.Label(panel, text="Keep your daily habit going", bg=CARD, fg=DARK,
                 font=(FONT, 16, "bold")).pack(anchor="w", padx=20, pady=(18, 5))
        tk.Label(panel, text="A few minutes of remembrance can make a difference.",
                 bg=CARD, fg=MUTED, font=(FONT, 10)).pack(anchor="w", padx=20, pady=(0, 14))

        buttons = tk.Frame(panel, bg=CARD)
        buttons.pack(anchor="w", padx=14, pady=(0, 18))
        for label, page in [("Daily Azkar", "azkar"), ("Tasbeeh", "tasbeeh"),
                            ("Leaderboard", "leaderboard")]:
            tk.Button(buttons, text=label, command=lambda p=page: self._go(p),
                      bg=GREEN if page == "azkar" else PALE,
                      fg="white" if page == "azkar" else GREEN,
                      activebackground=GREEN, activeforeground="white",
                      relief="flat", font=(FONT, 10, "bold"),
                      padx=16, pady=9, cursor="hand2", bd=0).pack(side="left", padx=6)

    def _stat(self, row, col, icon, title, value, accent):
        box = tk.Frame(self, bg=CARD, highlightthickness=1,
                       highlightbackground="#D8D1C1")
        box.grid(row=row, column=col, sticky="nsew",
                 padx=12, pady=8, ipadx=12, ipady=10)
        tk.Label(box, text=icon, bg=CARD, fg=accent, font=(
            FONT, 21, "bold")).pack(anchor="w", padx=14, pady=(8, 2))
        tk.Label(box, text=str(value), bg=CARD, fg=DARK, font=(
            FONT, 23, "bold")).pack(anchor="w", padx=14)
        tk.Label(box, text=title, bg=CARD, fg=MUTED, font=(
            FONT, 10)).pack(anchor="w", padx=14, pady=(2, 8))

    def _go(self, page):
        if callable(self.on_navigate):
            self.on_navigate(page)

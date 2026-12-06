import os
import sys

# يخلّي الملفات اللي جنب بعض تشوف بعض سواء شغّلت الملف لوحده أو من main.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk

# بنعيد استخدام الألوان والكلاسات اللي عملناها في home_view.py
from home_view import (
    BG, CARD, BORDER, GREEN, DARK, MUTED, GOLD, HIGHLIGHT, TEAL,
    FONT, MONO, Card, Sidebar, DEMO_DATA,
)

SEGMENT_BG = "#EEF2EC"
ME_CARD_BG = "#F2F7F2"
ME_CARD_BORDER = "#8DB8A0"

# ------------------------------------------------------------------
# بيانات تجريبية (بعدين هتيجي من الداتابيز، مرتبة بالنقاط من الأعلى)
# كل صف: (الاسم، الستريك، عدد جلسات الأذكار، عدد التسبيح، النقاط)
# ------------------------------------------------------------------
DEMO_LEADERBOARD = {
    "all": [
        ("Yusuf Al-Mansoor", 21, 42, 1620, 4820),
        ("Amina Siddiqui", 18, 36, 1310, 4190),
        ("Tariq Hassan", 14, 28, 1090, 3450),
        ("Omar Farooq", 11, 22, 940, 2980),
        ("Zainab Kareem", 9, 18, 810, 2540),
        ("Bilal Qureshi", 6, 14, 620, 1980),
    ],
    "week": [
        ("Amina Siddiqui", 18, 7, 210, 520),
        ("Tariq Hassan", 14, 6, 240, 480),
        ("Yusuf Al-Mansoor", 21, 6, 150, 430),
        ("Zainab Kareem", 9, 5, 120, 360),
        ("Omar Farooq", 11, 4, 90, 300),
        ("Bilal Qureshi", 6, 3, 60, 210),
    ],
}


class SegmentedToggle(tk.Frame):
    """زرارين جنب بعض (All time / This week) والمختار بيبقى أبيض."""

    def __init__(self, master, options, selected, on_change):
        super().__init__(master, bg=SEGMENT_BG, highlightthickness=1,
                         highlightbackground=BORDER)
        self.on_change = on_change
        self.buttons = {}
        for key, label in options:
            btn = tk.Label(self, text=label, font=(FONT, 9), padx=14, pady=6,
                           cursor="hand2")
            btn.pack(side="left", padx=3, pady=3)
            btn.bind("<Button-1>", lambda e, k=key: self.select(k, notify=True))
            self.buttons[key] = btn
        self.select(selected, notify=False)

    def select(self, key, notify=True):
        for k, btn in self.buttons.items():
            if k == key:
                btn.config(bg="white", fg=DARK, font=(FONT, 9, "bold"))
            else:
                btn.config(bg=SEGMENT_BG, fg=MUTED, font=(FONT, 9))
        if notify:
            self.on_change(key)


class PodiumCard(Card):
    """كارت من الكروت التلاتة اللي فوق (#1 و #2 و #3)."""

    ICONS = {1: "🏆", 2: "🏅", 3: "🥉"}

    def __init__(self, master, rank, row, me, gap_to_above=None):
        name, streak, _adhkar, _tasbih, points = row
        is_me = name == me
        super().__init__(master)
        if is_me:
            self.config(bg=ME_CARD_BG, highlightbackground=ME_CARD_BORDER)
        bg = ME_CARD_BG if is_me else CARD

        if is_me:
            label = f"#{rank} · You"
        elif rank == 1:
            label = "#1 Leader"
        else:
            label = f"#{rank}"

        top = tk.Frame(self, bg=bg)
        top.pack(fill="x", padx=18, pady=(16, 0))
        tk.Label(top, text=label, bg=bg, fg=DARK, font=(MONO, 9, "bold")).pack(side="left")
        tk.Label(top, text="👤" if is_me else self.ICONS.get(rank, ""),
                 bg=bg, fg=GOLD, font=(FONT, 10)).pack(side="right")

        tk.Label(self, text=name, bg=bg, fg=DARK,
                 font=(FONT, 11)).pack(anchor="w", padx=18, pady=(10, 0))
        tk.Label(self, text=f"{points:,} pts", bg=bg, fg=GREEN,
                 font=(MONO, 17, "bold")).pack(anchor="w", padx=18)

        sub = f"{streak}-day streak"
        if is_me and gap_to_above:
            sub += f" · {gap_to_above:,} pts to #{rank - 1}"
        tk.Label(self, text=sub, bg=bg, fg=MUTED,
                 font=(FONT, 8)).pack(anchor="w", padx=18, pady=(10, 16))


class LeaderboardTable(Card):
    """الجدول: عنوان الأعمدة + صف لكل عضو."""

    # (العنوان، الـ weight، المحاذاة)
    COLUMNS = [
        ("Rank", 0, "w"),
        ("Member", 3, "w"),
        ("Streak", 1, "w"),
        ("Sessions", 3, "w"),
        ("Points", 1, "e"),
    ]

    def __init__(self, master, rows, me):
        super().__init__(master)
        for col, (_title, weight, _a) in enumerate(self.COLUMNS):
            self.columnconfigure(col, weight=weight, minsize=70 if col == 0 else 0)

        # صف العناوين
        header_bg = "#F6F8F4"
        for col, (title, _w, anchor) in enumerate(self.COLUMNS):
            tk.Label(self, text=title, bg=header_bg, fg=DARK, font=(FONT, 8), anchor=anchor,
                     padx=18 if col in (0, 4) else 0).grid(row=0, column=col, sticky="ew", ipady=9)

        # صف لكل عضو (كل صف بياخد رقمين: المحتوى + الخط الفاصل)
        for i, (name, streak, adhkar, tasbih, points) in enumerate(rows, start=1):
            grid_row = i * 2 - 1
            is_me = name == me
            bg = HIGHLIGHT if is_me else CARD

            tk.Frame(self, bg=BORDER, height=1).grid(
                row=grid_row, column=0, columnspan=5, sticky="ew")

            cells = [
                tk.Label(self, text=f"#{i}", bg=bg, fg=DARK, font=(MONO, 9, "bold"), anchor="w", padx=18),
                self._member_cell(name, is_me, bg),
                tk.Label(self, text=f"{streak}d", bg=bg, fg=DARK, font=(MONO, 9, "bold"), anchor="w"),
                tk.Label(self, text=f"{adhkar} adhkar · {tasbih:,} tasbih", bg=bg, fg=MUTED,
                         font=(FONT, 9), anchor="w"),
                tk.Label(self, text=f"{points:,} pts", bg=bg, fg=GREEN if is_me else DARK,
                         font=(MONO, 9, "bold"), anchor="e", padx=18),
            ]
            for col, cell in enumerate(cells):
                cell.grid(row=grid_row + 1, column=col, sticky="nsew", ipady=11)

    def _member_cell(self, name, is_me, bg):
        """اسم العضو، ولو هو المستخدم بنحط بادج 'You' جنبه."""
        cell = tk.Frame(self, bg=bg)
        tk.Label(cell, text=name, bg=bg, fg=TEAL if is_me else DARK,
                 font=(FONT, 10)).pack(side="left")
        if is_me:
            tk.Label(cell, text="You", bg=GREEN, fg="white", font=(FONT, 8, "bold"),
                     padx=7).pack(side="left", padx=8)
        return cell


class LeaderboardView(tk.Frame):
    def __init__(self, master, data=None, leaderboard=None, on_navigate=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.data = data or DEMO_DATA
        self.leaderboard = leaderboard or DEMO_LEADERBOARD
        self.on_navigate = on_navigate
        self.period = "all"
        self.body = None
        self._build()

    def _build(self):
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        Sidebar(self, self.data, active="leaderboard", on_navigate=self.on_navigate).grid(
            row=0, column=0, sticky="ns")
        tk.Frame(self, bg=BORDER, width=1).grid(row=0, column=0, sticky="nse")

        self.content = tk.Frame(self, bg=BG)
        self.content.grid(row=0, column=1, sticky="nsew", padx=26, pady=22)
        self.content.columnconfigure(0, weight=1)

        self._header().grid(row=0, column=0, sticky="ew", pady=(0, 18))
        self._render_body()

    def _header(self):
        header = tk.Frame(self.content, bg=BG)
        titles = tk.Frame(header, bg=BG)
        titles.pack(side="left")
        tk.Label(titles, text="Points Leaderboard", bg=BG, fg=DARK,
                 font=(FONT, 19, "bold")).pack(anchor="w")
        tk.Label(titles, text="Friendly community standings across morning/evening adhkar and tasbih",
                 bg=BG, fg=MUTED, font=(FONT, 9)).pack(anchor="w")

        SegmentedToggle(
            header,
            options=[("all", "All time"), ("week", "This week")],
            selected=self.period,
            on_change=self._change_period,
        ).pack(side="right", anchor="n")
        return header

    def _change_period(self, period):
        self.period = period
        self._render_body()

    def _render_body(self):
        """بيمسح الكروت والجدول ويرسمهم من جديد حسب الفترة المختارة."""
        if self.body:
            self.body.destroy()
        self.body = tk.Frame(self.content, bg=BG)
        self.body.grid(row=1, column=0, sticky="new")
        self.body.columnconfigure((0, 1, 2), weight=1, uniform="podium")

        rows = self.leaderboard[self.period]
        me = self.data["name"]

        for i, row in enumerate(rows[:3]):
            gap = rows[i - 1][4] - row[4] if i > 0 else None
            PodiumCard(self.body, i + 1, row, me, gap_to_above=gap).grid(
                row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 9, 0 if i == 2 else 9))

        LeaderboardTable(self.body, rows, me).grid(
            row=1, column=0, columnspan=3, sticky="ew", pady=(20, 0))


# ------------------------------------------------------------------
# تشغيل الملف لوحده للتجربة: py leaderboard_view.py
# ------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("DailyZikr")
    root.geometry("990x700")
    LeaderboardView(root, on_navigate=print).pack(fill="both", expand=True)
    root.mainloop()

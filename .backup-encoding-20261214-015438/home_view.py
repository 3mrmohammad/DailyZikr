import tkinter as tk
import math
from pathlib import Path
from utils.arabic_text import display_arabic

APP_NAME = "Awrad"
APP_NAME_AR = "\u0623\u0648\u0631\u0627\u062f"

BG = "#FFFFFF"
SIDEBAR_BG = "#F4F7F2"
CARD = "#FFFFFF"
BORDER = "#DDE3DA"
GREEN = "#145A3F"
GREEN_LIGHT = "#D9F5E3"
DARK = "#1B2B25"
MUTED = "#6B7A72"
GOLD = "#9A6B00"
GOLD_BG = "#FBEFC9"
TRACK = "#E8EEE8"
HIGHLIGHT = "#F2F6F0"
TEAL = "#0F766E"

FONT = "Segoe UI"
MONO = "Consolas"
ARABIC = "Segoe UI"

class Card(tk.Frame):
    """Ã™â€¦Ã˜Â±Ã˜Â¨Ã˜Â¹ Ã˜Â£Ã˜Â¨Ã™Å Ã˜Â¶ Ã˜Â¨Ã˜Â­Ã˜Â¯Ã™Ë†Ã˜Â¯ Ã˜Â®Ã™ÂÃ™Å Ã™ÂÃ˜Â©. Ã™Æ’Ã™â€ž Ã˜Â§Ã™â€žÃ™Æ’Ã˜Â±Ã™Ë†Ã˜Âª Ã˜Â¨Ã˜ÂªÃ˜Â±Ã˜Â« Ã™â€¦Ã™â€ Ã™â€¡."""

    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            bg=CARD,
            highlightthickness=1,
            highlightbackground=BORDER,
            **kwargs,
        )


class ProgressBar(tk.Canvas):
    """Ã˜Â´Ã˜Â±Ã™Å Ã˜Â· Ã˜ÂªÃ™â€šÃ˜Â¯Ã™â€¦ Ã˜Â¨Ã™Å Ã˜ÂªÃ˜Â­Ã˜Â³Ã˜Â¨ Ã˜Â­Ã˜Â³Ã˜Â¨ Ã˜Â¹Ã˜Â±Ã˜Â¶ Ã˜Â§Ã™â€žÃ™â€ Ã˜Â§Ã™ÂÃ˜Â°Ã˜Â©."""

    def __init__(self, master, value, maximum, height=8):
        super().__init__(master, height=height, bg=CARD, highlightthickness=0)
        self.value = value
        self.maximum = maximum
        self.bind("<Configure>", self._draw)

    def _draw(self, event=None):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        self.create_rectangle(0, 0, w, h, fill=TRACK, outline="")
        filled = w * self.value / self.maximum
        self.create_rectangle(0, 0, filled, h, fill=GREEN, outline="")


class DayCircle(tk.Canvas):
    """Ã˜Â¯Ã˜Â§Ã™Å Ã˜Â±Ã˜Â© Ã˜Â§Ã™â€žÃ™Å Ã™Ë†Ã™â€¦ Ã™ÂÃ™Å  Ã˜Â§Ã™â€žÃ˜Â³Ã˜ÂªÃ˜Â±Ã™Å Ã™Æ’: done / today / empty."""

    def __init__(self, master, state):
        super().__init__(master, width=30, height=30, bg=CARD, highlightthickness=0)
        if state == "done":
            self.create_oval(2, 2, 28, 28, fill=GREEN_LIGHT, outline="#B7E4C7")
            self.create_text(15, 15, text="Ã¢Å“â€œ", fill=GREEN, font=(FONT, 9, "bold"))
        elif state == "today":
            self.create_oval(2, 2, 28, 28, fill=GOLD_BG, outline="#E8C766")
            self.create_oval(13, 13, 17, 17, fill=GOLD, outline="")
        else:
            self.create_oval(2, 2, 28, 28, fill=TRACK, outline=BORDER)


class CircleButton(tk.Canvas):
    """Ã˜Â²Ã˜Â±Ã˜Â§Ã˜Â± Ã˜Â¯Ã˜Â§Ã™Å Ã˜Â±Ã™Å  Ã˜Â£Ã˜Â®Ã˜Â¶Ã˜Â± (Ã˜Â¨Ã˜ÂªÃ˜Â§Ã˜Â¹ Ã˜Â§Ã™â€žÃ˜ÂªÃ˜Â³Ã˜Â¨Ã™Å Ã˜Â­)."""

    def __init__(self, master, text, command, size=40):
        super().__init__(
            master, width=size, height=size, bg=CARD,
            highlightthickness=0, cursor="hand2",
        )
        self.create_oval(1, 1, size - 1, size - 1, fill=GREEN, outline="")
        self.create_text(size / 2, size / 2, text=text, fill="white", font=(FONT, 14))
        self.bind("<Button-1>", lambda e: command())


class Sidebar(tk.Frame):
    PAGES = [
        ("home", "Ã¢Å’â€š", "Home"),
        ("adhkar", "Ã¢â€“Â¤", "Adhkar"),
        ("tasbih", "Ã¢ËœÂ", "Tasbih"),
        ("leaderboard", "Ã¢â€“Â¥", "Leaderboard"),
    ]

    def __init__(self, master, data, active="home", on_navigate=None):
        super().__init__(master, bg=SIDEBAR_BG, width=200)
        self.pack_propagate(False)
        self.data = data
        self.active = active
        self.on_navigate = on_navigate
        self._build()

    def _build(self):
        logo = tk.Frame(self, bg=SIDEBAR_BG)
        logo.pack(fill="x", padx=18, pady=(22, 20))
        logo_path = Path(__file__).resolve().parents[1] / "assets" / "icons" / "logo.png"
        logo_image = tk.PhotoImage(file=str(logo_path))
        scale = max(1, math.ceil(max(logo_image.width(), logo_image.height()) / 36))
        self.logo_image = logo_image.subsample(scale, scale)
        box = tk.Label(logo, image=self.logo_image, bg=SIDEBAR_BG, width=36, height=36)
        box.pack(side="left")
        names = tk.Frame(logo, bg=SIDEBAR_BG)
        names.pack(side="left", padx=8)
        tk.Label(names, text=APP_NAME, bg=SIDEBAR_BG, fg=DARK,
                 font=(FONT, 11, "bold")).pack(anchor="w")
        tk.Label(names, text=display_arabic(APP_NAME_AR), bg=SIDEBAR_BG, fg=DARK,
                 font=(ARABIC, 11)).pack(anchor="e")

        for page, icon, label in self.PAGES:
            self._nav_button(page, icon, label)

        self._profile_box()

    def _nav_button(self, page, icon, label):
        is_active = page == self.active
        btn = tk.Button(
            self,
            text=f"  {icon}   {label}",
            anchor="w",
            relief="flat",
            bd=0,
            highlightthickness=0,
            bg=GREEN if is_active else SIDEBAR_BG,
            fg="white" if is_active else DARK,
            activebackground=GREEN if is_active else "#E6EDE3",
            activeforeground="white" if is_active else DARK,
            font=(FONT, 10, "bold" if is_active else "normal"),
            padx=10,
            pady=9,
            cursor="hand2",
            command=lambda: self._go(page),
        )
        btn.pack(fill="x", padx=14, pady=2)

    def _profile_box(self):
        box = tk.Frame(self, bg="white", highlightthickness=1, highlightbackground=BORDER)
        box.pack(side="bottom", fill="x", padx=12, pady=14)

        top = tk.Frame(box, bg="white")
        top.pack(fill="x", padx=10, pady=(10, 2))
        tk.Label(top, text=self.data["name"], bg="white", fg=DARK,
                 font=(FONT, 9, "bold")).pack(side="left")
        tk.Label(top, text=f"Ã°Å¸â€Â¥ {self.data['streak']}d", bg=GOLD_BG, fg=GOLD,
                 font=(FONT, 8, "bold"), padx=6).pack(side="right")

        bottom = tk.Frame(box, bg="white")
        bottom.pack(fill="x", padx=10, pady=(0, 10))
        tk.Label(bottom, text="Total points", bg="white", fg=MUTED,
                 font=(FONT, 9)).pack(side="left")
        tk.Label(bottom, text=f"{self.data['total_points']:,} pts", bg="white", fg=GREEN,
                 font=(MONO, 9, "bold")).pack(side="right")

    def _go(self, page):
        if callable(self.on_navigate):
            self.on_navigate(page)


class SessionCard(Card):
    """Ã™Æ’Ã˜Â§Ã˜Â±Ã˜Âª Ã˜Â¬Ã™â€žÃ˜Â³Ã˜Â© Ã˜Â£Ã˜Â°Ã™Æ’Ã˜Â§Ã˜Â± Ã˜Â§Ã™â€žÃ˜ÂµÃ˜Â¨Ã˜Â§Ã˜Â­ (Ã˜Â§Ã™â€žÃ™Æ’Ã˜Â¨Ã™Å Ã˜Â± Ã™ÂÃ™Ë†Ã™â€š)."""

    def __init__(self, master, data, on_continue=None):
        super().__init__(master)
        done, total = data["morning_done"], data["morning_total"]
        left = total - done

        head = tk.Frame(self, bg=CARD)
        head.pack(fill="x", padx=24, pady=(20, 0))
        titles = tk.Frame(head, bg=CARD)
        titles.pack(side="left")
        tk.Label(titles, text="Ã¢Ëœâ‚¬  Active session", bg=CARD, fg=GOLD,
                 font=(FONT, 8, "bold")).pack(anchor="w")
        tk.Label(titles, text="Morning Adhkar", bg=CARD, fg=DARK,
                 font=(FONT, 15, "bold")).pack(anchor="w", pady=(4, 0))
        tk.Label(head, text="Ã˜Â£Ã™Å½Ã˜Â°Ã™â€™Ã™Æ’Ã™Å½Ã˜Â§Ã˜Â±Ã™Â Ã˜Â§Ã™â€žÃ˜ÂµÃ™Å½Ã™â€˜Ã˜Â¨Ã™Å½Ã˜Â§Ã˜Â­Ã™Â", bg=CARD, fg=GREEN,
                 font=(ARABIC, 24)).pack(side="right")

        row = tk.Frame(self, bg=CARD)
        row.pack(fill="x", padx=24, pady=(16, 6))
        tk.Label(row, text="Session progress", bg=CARD, fg=DARK,
                 font=(FONT, 9)).pack(side="left")
        tk.Label(row, text=f"{done} / {total} completed", bg=CARD, fg=DARK,
                 font=(MONO, 9, "bold")).pack(side="right")

        ProgressBar(self, done, total).pack(fill="x", padx=24)

        tk.Label(
            self,
            text=f"{left} invocations left to earn +{data['morning_reward']} pts "
                 f"and lock in today's morning streak.",
            bg=CARD, fg=MUTED, font=(FONT, 9), wraplength=380, justify="left",
        ).pack(anchor="w", padx=24, pady=(10, 14))

        tk.Frame(self, bg=BORDER, height=1).pack(fill="x", padx=24)

        foot = tk.Frame(self, bg=CARD)
        foot.pack(fill="x", padx=24, pady=14)
        tk.Label(foot, text=f"+{data['morning_reward']} pts reward", bg=CARD, fg=GOLD,
                 font=(MONO, 9, "bold")).pack(side="left")
        tk.Button(
            foot, text="Ã¢â€“Â¶  Continue morning adhkar", command=on_continue,
            bg=GREEN, fg="white", activebackground=GREEN, activeforeground="white",
            relief="flat", bd=0, font=(FONT, 10, "bold"),
            padx=18, pady=9, cursor="hand2",
        ).pack(side="right")


class EveningCard(Card):
    """Ã™Æ’Ã˜Â§Ã˜Â±Ã˜Âª Ã˜Â£Ã˜Â°Ã™Æ’Ã˜Â§Ã˜Â± Ã˜Â§Ã™â€žÃ™â€¦Ã˜Â³Ã˜Â§Ã˜Â¡ (Ã˜Â§Ã™â€žÃ˜ÂµÃ˜ÂºÃ™Å Ã˜Â± Ã˜ÂªÃ˜Â­Ã˜Âª)."""

    def __init__(self, master, data, on_open=None):
        super().__init__(master, cursor="hand2")

        inner = tk.Frame(self, bg=CARD)
        inner.pack(fill="x", padx=18, pady=16)

        tk.Label(inner, text="Ã¢ËœÂ¾", bg="#EAF0E8", fg=GREEN, font=(FONT, 16),
                 width=3, height=1).pack(side="left")

        text = tk.Frame(inner, bg=CARD)
        text.pack(side="left", padx=12)
        line = tk.Frame(text, bg=CARD)
        line.pack(anchor="w")
        tk.Label(line, text="Evening Adhkar", bg=CARD, fg=DARK,
                 font=(FONT, 10, "bold")).pack(side="left")
        tk.Label(line, text="Ã˜Â£Ã™Å½Ã˜Â°Ã™â€™Ã™Æ’Ã™Å½Ã˜Â§Ã˜Â±Ã™Â Ã˜Â§Ã™â€žÃ™â€™Ã™â€¦Ã™Å½Ã˜Â³Ã™Å½Ã˜Â§Ã˜Â¡Ã™Â", bg=CARD, fg=DARK,
                 font=(ARABIC, 13)).pack(side="left", padx=8)
        tk.Label(text,
                 text=f"{data['evening_total']} invocations Ã‚Â· Opens after Asr Ã‚Â· "
                      f"+{data['evening_reward']} pts",
                 bg=CARD, fg=MUTED, font=(FONT, 8)).pack(anchor="w")

        tk.Label(inner, text="Ã¢â€ â€™", bg=CARD, fg=DARK, font=(FONT, 11, "bold")).pack(side="right")
        tk.Label(inner, text=f"{data['evening_done']} / {data['evening_total']}",
                 bg=CARD, fg=DARK, font=(MONO, 9, "bold")).pack(side="right", padx=8)

        if on_open:
            for w in (self, inner, *inner.winfo_children()):
                w.bind("<Button-1>", lambda e: on_open())


class StreakCard(Card):
    DAYS = ["M", "T", "W", "T", "F", "S", "S"]

    def __init__(self, master, data):
        super().__init__(master)

        head = tk.Frame(self, bg=CARD)
        head.pack(fill="x", padx=20, pady=(16, 10))
        tk.Label(head, text="Ã°Å¸â€Â¥", bg=CARD, fg=GOLD, font=(FONT, 10)).pack(side="left")
        tk.Label(head, text="Daily Streak", bg=CARD, fg=DARK,
                 font=(FONT, 11, "bold")).pack(side="left", padx=6)
        tk.Label(head, text=f"{data['streak']} days", bg=CARD, fg=GOLD,
                 font=(MONO, 15, "bold")).pack(side="right")

        days = tk.Frame(self, bg=CARD)
        days.pack(fill="x", padx=20, pady=(0, 16))
        for i, (letter, state) in enumerate(zip(self.DAYS, data["week"])):
            days.columnconfigure(i, weight=1)
            tk.Label(days, text=letter, bg=CARD, fg=MUTED,
                     font=(FONT, 8)).grid(row=0, column=i, pady=(0, 4))
            DayCircle(days, state).grid(row=1, column=i)


class TasbihCard(Card):
    def __init__(self, master, data, on_tap=None):
        super().__init__(master)

        tk.Label(self, text="Quick Tasbih", bg=CARD, fg=MUTED,
                 font=(FONT, 8)).pack(anchor="w", padx=20, pady=(14, 0))

        body = tk.Frame(self, bg=CARD)
        body.pack(fill="x", padx=20, pady=(0, 14))
        body.columnconfigure(0, weight=1)

        tk.Label(body, text="Ã˜Â³Ã™ÂÃ˜Â¨Ã™â€™Ã˜Â­Ã™Å½Ã˜Â§Ã™â€ Ã™Å½ Ã˜Â§Ã™â€žÃ™â€žÃ™Å½Ã™â€˜Ã™â€¡Ã™Â", bg=CARD, fg=GREEN,
                 font=(ARABIC, 24)).grid(row=0, column=0)
        tk.Label(body, text=f"{data['tasbih_today']} recitations today Ã‚Â· +1 pt each",
                 bg=CARD, fg=MUTED, font=(FONT, 8)).grid(row=1, column=0, sticky="w")
        CircleButton(body, "Ã¢ËœÂ", on_tap or (lambda: None), size=40).grid(
            row=0, column=1, rowspan=2, padx=(8, 0))


class StandingsCard(Card):
    def __init__(self, master, data, on_view_all=None):
        super().__init__(master)

        head = tk.Frame(self, bg=CARD)
        head.pack(fill="x", padx=20, pady=(16, 8))
        tk.Label(head, text="Top Standings", bg=CARD, fg=DARK,
                 font=(FONT, 11, "bold")).pack(side="left")
        link = tk.Label(head, text="View all  Ã¢â‚¬Âº", bg=CARD, fg=GREEN,
                        font=(FONT, 9), cursor="hand2")
        link.pack(side="right")
        if on_view_all:
            link.bind("<Button-1>", lambda e: on_view_all())

        for i, (name, pts) in enumerate(data["standings"], start=1):
            is_me = name == data["name"]
            row = tk.Frame(self, bg=HIGHLIGHT if is_me else CARD)
            row.pack(fill="x", padx=12 if is_me else 20)
            inner_pad = 8 if is_me else 0
            color = TEAL if is_me else DARK

            tk.Label(row, text=f"#{i}", bg=row["bg"], fg=MUTED if not is_me else TEAL,
                     font=(MONO, 9, "bold")).pack(side="left", padx=(inner_pad, 10), pady=9)
            tk.Label(row, text=name + (" (You)" if is_me else ""), bg=row["bg"], fg=color,
                     font=(FONT, 9)).pack(side="left")
            tk.Label(row, text=f"{pts:,} pts", bg=row["bg"], fg=GREEN if is_me else DARK,
                     font=(MONO, 9, "bold")).pack(side="right", padx=(0, inner_pad))

            if i < len(data["standings"]) and not is_me:
                tk.Frame(self, bg=BORDER, height=1).pack(fill="x", padx=20)

        tk.Frame(self, bg=CARD, height=10).pack()


class HomeView(tk.Frame):
    def __init__(self, master, data=None, on_navigate=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.data = data
        self.on_navigate = on_navigate
        self._build()

    def _build(self):
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        Sidebar(self, self.data, active="home", on_navigate=self.on_navigate).grid(
            row=0, column=0, sticky="ns")
        tk.Frame(self, bg=BORDER, width=1).grid(row=0, column=0, sticky="nse")

        content = tk.Frame(self, bg=BG)
        content.grid(row=0, column=1, sticky="nsew", padx=26, pady=22)
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=2, minsize=290)

        self._header(content).grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 18))

        left = tk.Frame(content, bg=BG)
        left.grid(row=1, column=0, sticky="new", padx=(0, 18))
        SessionCard(left, self.data, on_continue=lambda: self._go("adhkar")).pack(fill="x")
        EveningCard(left, self.data, on_open=lambda: self._go("adhkar")).pack(fill="x", pady=(18, 0))

        right = tk.Frame(content, bg=BG)
        right.grid(row=1, column=1, sticky="new")
        StreakCard(right, self.data).pack(fill="x")
        TasbihCard(right, self.data, on_tap=lambda: self._go("tasbih")).pack(fill="x", pady=(18, 0))
        StandingsCard(right, self.data, on_view_all=lambda: self._go("leaderboard")).pack(
            fill="x", pady=(18, 0))

    def _header(self, master):
        header = tk.Frame(master, bg=BG)

        titles = tk.Frame(header, bg=BG)
        titles.pack(side="left")
        first_name = self.data["name"].split()[0]
        tk.Label(titles, text=f"Assalamu Alaikum, {first_name}", bg=BG, fg=DARK,
                 font=(FONT, 19, "bold")).pack(anchor="w")
        tk.Label(titles, text=f"{self.data['date_text']} Ã‚Â· {self.data['window_text']}",
                 bg=BG, fg=MUTED, font=(FONT, 9)).pack(anchor="w")

        pill = tk.Frame(header, bg=BG, highlightthickness=1, highlightbackground=BORDER)
        pill.pack(side="right", anchor="n")
        tk.Label(pill, text="Ã¢Ëœâ€¦", bg=BG, fg=GOLD, font=(FONT, 9)).pack(side="left", padx=(12, 4), pady=8)
        tk.Label(pill, text="Today:", bg=BG, fg=MUTED, font=(FONT, 9)).pack(side="left")
        tk.Label(pill, text=f"+{self.data['today_points']} pts", bg=BG, fg=GOLD,
                 font=(MONO, 9, "bold")).pack(side="left", padx=(5, 14))
        return header

    def _go(self, page):
        if callable(self.on_navigate):
            self.on_navigate(page)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Awrad | أوراد")
    root.geometry("990x790")
    HomeView(root, on_navigate=print).pack(fill="both", expand=True)
    root.mainloop()

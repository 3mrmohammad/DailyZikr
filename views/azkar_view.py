
import tkinter as tk
from tkinter import ttk

BG = "#073D31"
CARD = "#FFFDF6"
GREEN = "#27845D"
DARK = "#123D32"
MUTED = "#718078"
PALE = "#E5EBDD"
GOLD = "#D6A83F"
WHITE = "#FFFFFF"
FONT = "Segoe UI"
ARABIC_FONT = "Tahoma"


class AzkarView(tk.Frame):
    def __init__(self, master, on_navigate=None, user_data=None, azkar=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_navigate = on_navigate
        self.user_data = user_data if user_data is not None else {
            "name": "Guest", "score": 0, "streak": 0
        }
        self.azkar = azkar if azkar is not None else [
            {"text": "سُبْحَانَ اللَّهِ وَبِحَمْدِهِ", "target": 100,
             "reference": "A simple remembrance with great reward"},
            {"text": "أَسْتَغْفِرُ اللَّهَ وَأَتُوبُ إِلَيْهِ", "target": 100,
             "reference": "Seeking forgiveness"},
            {"text": "اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَى نَبِيِّنَا مُحَمَّد", "target": 50,
             "reference": "Sending blessings upon the Prophet ﷺ"}
        ]
        self.index = 0
        self.count = 0
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        tk.Label(self, text="Daily Azkar", bg=BG, fg=CARD,
                 font=(FONT, 24, "bold")).grid(row=0, column=0, pady=(28, 4))
        tk.Label(self, text="Take a quiet moment and remember Allah",
                 bg=BG, fg="#C7D8CE", font=(FONT, 11)).grid(row=1, column=0, pady=(0, 18))

        card = tk.Frame(self, bg=CARD, highlightthickness=1,
                        highlightbackground="#D8D1C1")
        card.grid(row=2, column=0, padx=30, pady=8, sticky="nsew")
        card.columnconfigure(0, weight=1)

        self.kind = tk.Label(card, text="", bg=PALE, fg=GREEN,
                             font=(FONT, 10, "bold"), padx=16, pady=8)
        self.kind.grid(row=0, column=0, pady=(28, 16))

        self.verse = tk.Label(card, text="", bg=CARD, fg=DARK,
                              font=(ARABIC_FONT, 23, "bold"),
                              wraplength=680, justify="center")
        self.verse.grid(row=1, column=0, padx=28, pady=16)

        self.reference = tk.Label(card, text="", bg=CARD, fg=MUTED,
                                  font=(FONT, 10))
        self.reference.grid(row=2, column=0, pady=5)

        self.progress = tk.Label(card, text="", bg=CARD, fg=GREEN,
                                 font=(FONT, 12, "bold"))
        self.progress.grid(row=3, column=0, pady=(18, 7))

        style = ttk.Style()
        style.configure("Azkar.Horizontal.TProgressbar",
                        troughcolor="#E4E8DC", background=GREEN,
                        bordercolor=CARD, lightcolor=GREEN, darkcolor=GREEN)
        self.bar = ttk.Progressbar(card, length=340, mode="determinate",
                                   style="Azkar.Horizontal.TProgressbar")
        self.bar.grid(row=4, column=0, pady=8)

        buttons = tk.Frame(card, bg=CARD)
        buttons.grid(row=5, column=0, pady=(20, 28))
        self._button(buttons, "Count +1", self.increment,
                     GREEN, WHITE).pack(side="left", padx=7)
        self._button(buttons, "Next Dhikr", self.next_azkar,
                     PALE, GREEN).pack(side="left", padx=7)

        self.status = tk.Label(self, text="", bg=BG, fg="#D9E7DB",
                               font=(FONT, 10, "bold"))
        self.status.grid(row=3, column=0, pady=10)
        self._refresh()

    def _button(self, parent, text, command, bg, fg):
        return tk.Button(parent, text=text, command=command, bg=bg, fg=fg,
                         activebackground=bg, activeforeground=fg, relief="flat",
                         font=(FONT, 11, "bold"), padx=24, pady=11,
                         cursor="hand2", bd=0)

    def _refresh(self):
        item = self.azkar[self.index]
        self.kind.config(text=f"DHIKR {self.index + 1} OF {len(self.azkar)}")
        self.verse.config(text=item["text"])
        self.reference.config(text=item.get("reference", ""))
        target = max(1, int(item.get("target", 33)))
        self.progress.config(text=f"{self.count} / {target}")
        self.bar["maximum"] = target
        self.bar["value"] = min(self.count, target)

    def increment(self):
        target = int(self.azkar[self.index].get("target", 33))
        if self.count < target:
            self.count += 1
            self.user_data["score"] = self.user_data.get("score", 0) + 1
            self.status.config(text="May Allah accept it.")
        if self.count >= target:
            self.status.config(text="Well done! You completed this dhikr.")
        self._refresh()

    def next_azkar(self):
        self.index = (self.index + 1) % len(self.azkar)
        self.count = 0
        self.status.config(text="")
        self._refresh()

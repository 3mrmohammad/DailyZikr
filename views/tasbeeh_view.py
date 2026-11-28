
import tkinter as tk

BG = "#073D31"
CARD = "#FFFDF6"
GREEN = "#27845D"
DARK = "#123D32"
MUTED = "#718078"
PALE = "#E5EBDD"
GOLD = "#D6A83F"
FONT = "Segoe UI"


class TasbeehView(tk.Frame):
    def __init__(self, master, on_count=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_count = on_count
        self.count = 0
        self.target = 33
        self.target_var = tk.StringVar(value="33")
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        tk.Label(self, text="Tasbeeh Counter", bg=BG, fg=CARD,
                 font=(FONT, 24, "bold")).grid(row=0, column=0, pady=(28, 5))
        tk.Label(self, text="Tap the button with every remembrance",
                 bg=BG, fg="#C7D8CE", font=(FONT, 11)).grid(row=1, column=0, pady=(0, 18))

        card = tk.Frame(self, bg=CARD, highlightthickness=1,
                        highlightbackground="#D8D1C1")
        card.grid(row=2, column=0, padx=30, pady=8, ipadx=38, ipady=24)

        tk.Label(card, text="CURRENT COUNT", bg=CARD, fg=MUTED,
                 font=(FONT, 10, "bold")).pack(pady=(18, 2))
        self.number = tk.Label(card, text="0", bg=CARD, fg=GREEN,
                               font=(FONT, 52, "bold"))
        self.number.pack(pady=5)
        self.progress = tk.Label(card, text="0 / 33", bg=CARD, fg=MUTED,
                                 font=(FONT, 11))
        self.progress.pack(pady=5)

        tk.Button(card, text="+1", command=self.increment, bg=GREEN, fg="white",
                  activebackground=GREEN, activeforeground="white", relief="flat",
                  font=(FONT, 18, "bold"), width=12, pady=12,
                  cursor="hand2", bd=0).pack(pady=18)

        row = tk.Frame(card, bg=CARD)
        row.pack(pady=(0, 15))
        tk.Label(row, text="Target:", bg=CARD, fg=DARK,
                 font=(FONT, 10, "bold")).pack(side="left", padx=6)
        menu = tk.OptionMenu(row, self.target_var, "33", "50", "100",
                             command=self._set_target)
        menu.config(bg=PALE, fg=GREEN, activebackground=PALE,
                    relief="flat", font=(FONT, 10), highlightthickness=0)
        menu["menu"].config(bg=CARD, fg=DARK, font=(FONT, 10))
        menu.pack(side="left")
        tk.Button(row, text="Reset", command=self.reset, bg=PALE, fg=GREEN,
                  relief="flat", font=(FONT, 10, "bold"), padx=14, pady=7,
                  cursor="hand2", bd=0).pack(side="left", padx=8)

        self.message = tk.Label(self, text="", bg=BG, fg="#D9E7DB",
                                font=(FONT, 10, "bold"))
        self.message.grid(row=3, column=0, pady=8)

    def _set_target(self, value):
        self.target = int(value)
        self._refresh()

    def increment(self):
        self.count += 1
        self._refresh()
        if callable(self.on_count):
            self.on_count(self.count)
        self.message.config(
            text="MashaAllah! You reached your goal." if self.count >= self.target
            else "May Allah accept it."
        )

    def reset(self):
        self.count = 0
        self.message.config(text="")
        self._refresh()

    def _refresh(self):
        self.number.config(text=str(self.count))
        self.progress.config(text=f"{self.count} / {self.target}")

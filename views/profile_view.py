
import tkinter as tk

BG = "#073D31"
CARD = "#FFFDF6"
GREEN = "#27845D"
DARK = "#123D32"
MUTED = "#718078"
PALE = "#E5EBDD"
GOLD = "#D6A83F"
FONT = "Segoe UI"


class ProfileView(tk.Frame):
    def __init__(self, master, on_navigate=None, user_data=None, on_save=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_navigate = on_navigate
        self.on_save = on_save
        self.user_data = user_data if user_data is not None else {
            "name": "Guest", "email": "", "score": 0, "streak": 0
        }
        self.name_var = tk.StringVar(value=self.user_data.get("name", ""))
        self.email_var = tk.StringVar(value=self.user_data.get("email", ""))
        self._build()

    def _build(self):
        tk.Label(self, text="My Profile", bg=BG, fg=CARD,
                 font=(FONT, 28, "bold")).pack(anchor="w", padx=28, pady=(28, 16))
        card = tk.Frame(self, bg=CARD, highlightthickness=1,
                        highlightbackground="#D8D1C1")
        card.pack(fill="x", padx=28, pady=8)

        tk.Label(card, text="?", bg=PALE, fg=GREEN,
                 font=(FONT, 40, "bold"), width=4, height=2).pack(pady=(20, 8))
        self._field(card, "Full Name", self.name_var)
        self._field(card, "Email Address", self.email_var)

        stats = tk.Frame(card, bg=CARD)
        stats.pack(pady=18)
        for title, value in (("Total Points", self.user_data.get("score", 0)),
                             ("Day Streak", self.user_data.get("streak", 0))):
            box = tk.Frame(stats, bg=PALE)
            box.pack(side="left", padx=8, ipadx=24, ipady=12)
            tk.Label(box, text=str(value), bg=PALE, fg=GREEN,
                     font=(FONT, 18, "bold")).pack()
            tk.Label(box, text=title, bg=PALE, fg=MUTED,
                     font=(FONT, 9)).pack()

        tk.Button(card, text="Save Changes", command=self._save, bg=GREEN, fg="white",
                  activebackground=GREEN, activeforeground="white", relief="flat",
                  font=(FONT, 10, "bold"), padx=24, pady=10,
                  cursor="hand2", bd=0).pack(pady=(4, 22))

    def _field(self, parent, label, variable):
        tk.Label(parent, text=label, bg=CARD, fg=DARK,
                 font=(FONT, 10, "bold")).pack(anchor="w", padx=35, pady=(8, 4))
        tk.Entry(parent, textvariable=variable, justify="left", bg="#EDEBDD",
                 fg=DARK, relief="flat", font=(FONT, 11), width=42,
                 highlightthickness=1, highlightbackground="#DED8C8").pack(fill="x", ipady=9, padx=35)

    def _save(self):
        self.user_data["name"] = self.name_var.get().strip()
        self.user_data["email"] = self.email_var.get().strip()
        if callable(self.on_save):
            self.on_save(self.user_data)


import tkinter as tk
from tkinter import messagebox


BG = "#073D31"
CARD = "#FFFDF6"
GREEN = "#27845D"
DARK = "#123D32"
MUTED = "#718078"
PALE = "#E5EBDD"
GOLD = "#D6A83F"
FONT = "Segoe UI"


class SettingsView(tk.Frame):
    def __init__(self, master, on_save=None, settings=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_save = on_save
        self.settings = settings if settings is not None else {
            "daily_goal": 100, "reminders": True, "sound": False
        }
        self.goal = tk.StringVar(
            value=str(self.settings.get("daily_goal", 100)))
        self.reminders = tk.BooleanVar(
            value=self.settings.get("reminders", True))
        self.sound = tk.BooleanVar(value=self.settings.get("sound", False))
        self._build()

    def _build(self):
        tk.Label(self, text="Settings", bg=BG, fg=CARD,
                 font=(FONT, 24, "bold")).pack(anchor="w", padx=28, pady=(28, 5))
        tk.Label(self, text="Make the app work the way you like",
                 bg=BG, fg="#C7D8CE", font=(FONT, 11)).pack(anchor="w", padx=30, pady=(0, 18))

        card = tk.Frame(self, bg=CARD, highlightthickness=1,
                        highlightbackground="#D8D1C1")
        card.pack(fill="x", padx=28, pady=8)

        tk.Label(card, text="Daily Goal (number of dhikr)", bg=CARD, fg=DARK,
                 font=(FONT, 10, "bold")).pack(anchor="w", padx=24, pady=(22, 8))
        tk.Entry(card, textvariable=self.goal, justify="left", bg="#EDEBDD",
                 fg=DARK, relief="flat", font=(FONT, 11), width=18,
                 highlightthickness=1, highlightbackground="#DED8C8").pack(
                     anchor="w", padx=24, ipady=8)

        for text, variable in [("Enable Reminders", self.reminders),
                               ("Enable Notification Sound", self.sound)]:
            tk.Checkbutton(card, text=text, variable=variable, bg=CARD, fg=DARK,
                           activebackground=CARD, selectcolor=PALE,
                           font=(FONT, 10), padx=4).pack(anchor="w", padx=20, pady=10)

        tk.Button(card, text="Save Settings", command=self._save, bg=GREEN, fg="white",
                  activebackground=GREEN, activeforeground="white", relief="flat",
                  font=(FONT, 10, "bold"), padx=24, pady=10,
                  cursor="hand2", bd=0).pack(anchor="w", padx=22, pady=22)

    def _save(self):
        try:
            goal = int(self.goal.get())
            if goal < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid value", "Daily goal must be a number greater than zero.")
            return

        self.settings.update({
            "daily_goal": goal,
            "reminders": self.reminders.get(),
            "sound": self.sound.get()
        })
        if callable(self.on_save):
            self.on_save(self.settings)
        messagebox.showinfo("Saved", "Your settings have been saved.")

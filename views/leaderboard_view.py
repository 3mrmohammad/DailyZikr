
import tkinter as tk

BG = "#073D31"
CARD = "#FFFDF6"
GREEN = "#27845D"
DARK = "#123D32"
MUTED = "#718078"
PALE = "#E5EBDD"
GOLD = "#D6A83F"
FONT = "Segoe UI"


class LeaderboardView(tk.Frame):
    def __init__(self, master, on_navigate=None, leaderboard=None,
                 current_user=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_navigate = on_navigate
        self.current_user = current_user or ""
        self.rows = leaderboard if leaderboard is not None else []
        self._build()

    def _build(self):
        tk.Label(self, text="Leaderboard", bg=BG, fg=CARD,
                 font=(FONT, 24, "bold")).pack(anchor="w", padx=28, pady=(28, 4))
        tk.Label(self, text="See how you rank and keep going",
                 bg=BG, fg="#C7D8CE", font=(FONT, 11)).pack(
                     anchor="w", padx=30, pady=(0, 18))

        card = tk.Frame(self, bg=CARD, highlightthickness=1,
                        highlightbackground="#D8D1C1")
        card.pack(fill="both", expand=True, padx=28, pady=8)

        header = tk.Frame(card, bg=PALE)
        header.pack(fill="x", padx=14, pady=14)
        for text in ("RANK", "USER", "POINTS"):
            tk.Label(header, text=text, bg=PALE, fg=GREEN,
                     font=(FONT, 10, "bold"), width=20).pack(side="left", padx=3, pady=10)

        sorted_users = sorted(
            self.rows, key=lambda item: item.get("score", 0), reverse=True)
        if not sorted_users:
            tk.Label(card, text="No users yet", bg=CARD, fg=DARK,
                     font=(FONT, 16, "bold")).pack(pady=(55, 8))
            tk.Label(card, text="Your leaderboard will appear here once scores are available.",
                     bg=CARD, fg=MUTED, font=(FONT, 10)).pack(pady=(0, 55))
            return

        for rank, user in enumerate(sorted_users, 1):
            row_bg = "#F1EBDD" if rank % 2 == 0 else CARD
            line = tk.Frame(card, bg=row_bg)
            line.pack(fill="x", padx=14)
            name = user.get("name", "User")
            color = GOLD if rank == 1 else GREEN if name == self.current_user else DARK
            values = (f"#{rank}", name, str(user.get("score", 0)))
            for value in values:
                tk.Label(line, text=value, bg=row_bg, fg=color,
                         font=(FONT, 11, "bold" if rank == 1 else "normal"),
                         width=20).pack(side="left", padx=3, pady=14)

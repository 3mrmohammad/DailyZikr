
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


class RegisterView(tk.Frame):
    def __init__(self, master, on_register=None, on_navigate=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_register = on_register
        self.on_navigate = on_navigate
        self.name = tk.StringVar()
        self.email = tk.StringVar()
        self.password = tk.StringVar()
        self.confirm = tk.StringVar()
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        card = tk.Frame(self, bg=CARD, highlightthickness=1,
                        highlightbackground="#D8D1C1")
        card.grid(row=0, column=0, padx=25, pady=20, ipadx=30, ipady=18)

        tk.Label(card, text="Create Account", bg=CARD, fg=DARK,
                 font=(FONT, 21, "bold")).pack(pady=(12, 5))
        tk.Label(card, text="Start your remembrance journey today",
                 bg=CARD, fg=MUTED, font=(FONT, 10)).pack(pady=(0, 12))

        for label, var, show in [
            ("Full Name", self.name, None),
            ("Email Address", self.email, None),
            ("Password", self.password, "•"),
            ("Confirm Password", self.confirm, "•")
        ]:
            self._field(card, label, var, show)

        tk.Button(card, text="Create Account", command=self._submit, bg=GREEN, fg="white",
                  activebackground=GREEN, activeforeground="white", relief="flat",
                  font=(FONT, 11, "bold"), padx=28, pady=10,
                  cursor="hand2", bd=0).pack(fill="x", padx=28, pady=(16, 8))
        tk.Button(card, text="Already have an account?  Log In",
                  command=lambda: self._go("login"), bg=CARD, fg=GREEN,
                  relief="flat", font=(FONT, 10), cursor="hand2").pack(pady=(0, 12))

    def _field(self, parent, label, var, show=None):
        tk.Label(parent, text=label, bg=CARD, fg=DARK,
                 font=(FONT, 9, "bold")).pack(anchor="w", padx=28, pady=(5, 3))
        tk.Entry(parent, textvariable=var, show=show or "", justify="left",
                 relief="flat", bg="#EDEBDD", fg=DARK, insertbackground=DARK,
                 font=(FONT, 10), width=36, highlightthickness=1,
                 highlightbackground="#DED8C8").pack(ipady=8, padx=28)

    def _submit(self):
        values = [self.name.get().strip(), self.email.get().strip(),
                  self.password.get(), self.confirm.get()]
        if not all(values):
            messagebox.showwarning("Missing information",
                                   "Please complete all fields.")
            return
        if self.password.get() != self.confirm.get():
            messagebox.showerror(
                "Password error", "The passwords do not match.")
            return
        data = {"name": values[0], "email": values[1], "password": values[2]}
        if callable(self.on_register):
            self.on_register(data)
        else:
            messagebox.showinfo(
                "Ready to connect", "Registration details are ready for the backend.")

    def _go(self, page):
        if callable(self.on_navigate):
            self.on_navigate(page)

<<<<<<< HEAD
import tkinter as tk
from tkinter import ttk


class RegisterView(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.confirm_var = tk.StringVar()
        self.error_var = tk.StringVar()

        card = ttk.Frame(self, padding=30)
        card.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(card, text="Create account", font=("Arial", 22, "bold")).pack(pady=(0, 5))
        ttk.Label(card, text="أذكار", font=("Arial", 16)).pack(pady=(0, 20))

        ttk.Label(card, text="Username").pack(anchor="w")
        username_entry = ttk.Entry(card, textvariable=self.username_var, width=30)
        username_entry.pack(pady=(0, 10))

        ttk.Label(card, text="Password").pack(anchor="w")
        ttk.Entry(card, textvariable=self.password_var, show="•", width=30).pack(pady=(0, 10))

        ttk.Label(card, text="Confirm password").pack(anchor="w")
        confirm_entry = ttk.Entry(card, textvariable=self.confirm_var, show="•", width=30)
        confirm_entry.pack(pady=(0, 10))

        ttk.Label(card, textvariable=self.error_var, foreground="red").pack(pady=(0, 5))

        ttk.Button(card, text="Sign up", command=self.register, width=28).pack(pady=(0, 10))

        # the link back to login
        ttk.Button(
            card, text="Already have an account? Log in",
            command=self.go_to_login
        ).pack()

        confirm_entry.bind("<Return>", lambda e: self.register())
        username_entry.focus()

    def go_to_login(self):
        from ui.login_view import LoginView
        self.app.show(LoginView)

    def register(self):
        username = self.username_var.get().strip()
        password = self.password_var.get()

        if not username or not password:
            self.error_var.set("Please fill in all fields.")
            return
        if len(password) < 6:
            self.error_var.set("Password must be at least 6 characters.")
            return
        if password != self.confirm_var.get():
            self.error_var.set("Passwords don't match.")
            return

        # TODO: ok = auth.signup(username, password)
        # TODO: if not ok -> self.error_var.set("Username already taken."); return
        print("register:", username)

        self.go_to_login()      # after a successful signup, send them to login
=======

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
>>>>>>> 4b583b1454ab818e72b3184eb1b3284d1a16a273

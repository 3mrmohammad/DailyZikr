<<<<<<< HEAD
import tkinter as tk
from tkinter import ttk


class LoginView(ttk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.error_var = tk.StringVar()

        card = ttk.Frame(self, padding=30)
        card.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(card, text="Welcome back", font=("Arial", 22, "bold")).pack(pady=(0, 5))
        ttk.Label(card, text="أذكار", font=("Arial", 16)).pack(pady=(0, 20))

        ttk.Label(card, text="Username").pack(anchor="w")
        username_entry = ttk.Entry(card, textvariable=self.username_var, width=30)
        username_entry.pack(pady=(0, 10))

        ttk.Label(card, text="Password").pack(anchor="w")
        password_entry = ttk.Entry(card, textvariable=self.password_var, show="•", width=30)
        password_entry.pack(pady=(0, 10))

        ttk.Label(card, textvariable=self.error_var, foreground="red").pack(pady=(0, 5))

        ttk.Button(card, text="Log in", command=self.login, width=28).pack(pady=(0, 10))

        # the link to the register screen
        ttk.Button(
            card, text="No account? Sign up",
            command=lambda: self.app.show(RegisterView_ref())
        ).pack()

        password_entry.bind("<Return>", lambda e: self.login())
        username_entry.bind("<Return>", lambda e: password_entry.focus())
        username_entry.focus()

    def login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get()

        if not username or not password:
            self.error_var.set("Please fill in all fields.")
            return

        # TODO: user = auth.login(username, password)
        # TODO: if user is None -> self.error_var.set("Wrong username or password."); return
        # TODO: self.app.current_user = user
        # TODO: self.app.show(MainView)
        print("login:", username)


def RegisterView_ref():
    # imported inside the function to avoid a circular import
    from ui.register_view import RegisterView
    return RegisterView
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


class LoginView(tk.Frame):
    def __init__(self, master, on_login=None, on_navigate=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.on_login = on_login
        self.on_navigate = on_navigate
        self.email = tk.StringVar()
        self.password = tk.StringVar()
        self._build()

    def _build(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        card = tk.Frame(self, bg=CARD, highlightthickness=1,
                        highlightbackground="#D8D1C1")
        card.grid(row=0, column=0, padx=30, pady=30, ipadx=34, ipady=22)

        tk.Label(card, text="☾", bg=CARD, fg=GREEN,
                 font=(FONT, 34, "bold")).pack(pady=(12, 2))
        tk.Label(card, text="Welcome Back", bg=CARD, fg=DARK,
                 font=(FONT, 22, "bold")).pack()
        tk.Label(card, text="Log in to continue your journey",
                 bg=CARD, fg=MUTED, font=(FONT, 10)).pack(pady=(5, 20))

        self._field(card, "Email Address", self.email)
        self._field(card, "Password", self.password, show="•")

        tk.Button(card, text="Log In", command=self._submit, bg=GREEN, fg="white",
                  activebackground=GREEN, activeforeground="white", relief="flat",
                  font=(FONT, 11, "bold"), padx=30, pady=11, cursor="hand2",
                  bd=0).pack(fill="x", padx=28, pady=(18, 10))
        tk.Button(card, text="Don't have an account?  Sign Up",
                  command=lambda: self._go("register"), bg=CARD, fg=GREEN,
                  relief="flat", font=(FONT, 10), cursor="hand2").pack(pady=(2, 12))

    def _field(self, parent, label, variable, show=None):
        tk.Label(parent, text=label, bg=CARD, fg=DARK,
                 font=(FONT, 10, "bold")).pack(anchor="w", padx=28, pady=(8, 5))
        tk.Entry(parent, textvariable=variable, show=show or "",
                 justify="left", relief="flat", bg="#EDEBDD", fg=DARK,
                 insertbackground=DARK, font=(FONT, 11), width=34,
                 highlightthickness=1, highlightbackground="#DED8C8").pack(ipady=10, padx=28)

    def _submit(self):
        email = self.email.get().strip()
        password = self.password.get()
        if not email or not password:
            messagebox.showwarning("Missing information",
                                   "Please enter your email and password.")
            return
        if callable(self.on_login):
            self.on_login(email, password)
        else:
            messagebox.showinfo("Ready to connect",
                                "Login details are ready for the backend.")

    def _go(self, page):
        if callable(self.on_navigate):
            self.on_navigate(page)
>>>>>>> 4b583b1454ab818e72b3184eb1b3284d1a16a273

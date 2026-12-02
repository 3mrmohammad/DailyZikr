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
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
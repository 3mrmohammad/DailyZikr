from tkinter import messagebox

from services.auth_service import AuthService


class AuthController:
    """Connect login and registration views to authentication rules."""

    def __init__(self, app, auth_service=None):
        self.app = app
        self.auth_service = auth_service or AuthService()

    def login(self, email, password):
        try:
            user = self.auth_service.login(email, password)
        except ValueError as error:
            messagebox.showerror("Login failed", str(error), parent=self.app)
            return

        self.app.current_user = user
        messagebox.showinfo("Welcome", "You are now logged in.", parent=self.app)

    def register(self, data):
        try:
            self.auth_service.register(
                name=data["name"],
                email=data["email"],
                password=data["password"],
            )
        except ValueError as error:
            messagebox.showerror("Registration failed", str(error), parent=self.app)
            return

        messagebox.showinfo(
            "Account created",
            "Your account has been created. You can now log in.",
            parent=self.app,
        )
        self.app.show("login")

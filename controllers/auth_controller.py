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

        self.app.set_current_user(user)
        self.app.show("home")

    def register(self, data):
        try:
            user = self.auth_service.register(
                name=data["name"],
                email=data["email"],
                password=data["password"],
            )
        except ValueError as error:
            messagebox.showerror("Registration failed", str(error), parent=self.app)
            return

        self.app.set_current_user(user)
        messagebox.showinfo("Account created", "Your account has been created.", parent=self.app)
        self.app.show("home")

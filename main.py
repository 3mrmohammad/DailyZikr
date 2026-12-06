import tkinter as tk

from controllers.auth_controller import AuthController
from views.login_view import LoginView
from views.register_view import RegisterView


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("DailyZikr")
        self.geometry("420x520")
        self.current_user = None
        self.frame = None
        self.auth_controller = AuthController(self)
        self.show("login")

    def show(self, page):
        if self.frame:
            self.frame.destroy()

        if page == "login":
            self.frame = LoginView(
                self,
                on_login=self.auth_controller.login,
                on_navigate=self.show,
            )
        elif page == "register":
            self.frame = RegisterView(
                self,
            on_register=self.auth_controller.register,
                on_navigate=self.show,
            )

        self.frame.pack(fill="both", expand=True)

if __name__ == "__main__":
    App().mainloop()

import tkinter as tk
from views.login_view import LoginView
from views.register_view import RegisterView


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("DailyZikr")
        self.geometry("420x520")
        self.current_user = None
        self.frame = None
        self.show(LoginView)          # app always starts on login

    def show(self, frame_class):
        if self.frame:
            self.frame.destroy()
        self.frame = frame_class(self, self)
        self.frame.pack(fill="both", expand=True)


if __name__ == "__main__":
    App().mainloop()
import os
import sys
import tkinter as tk
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "views"))

from database.connection import initialize_database
from controllers.auth_controller import AuthController
from views.login_view import LoginView
from views.register_view import RegisterView
from views.home_view import HomeView
from views.adhkar_view import AdhkarView
from views.leaderboard_view import LeaderboardView
from views.azkar_data import ALL_ADHKAR, TASBIH
from repositories.azkar_repository import AzkarRepository
from repositories.progress_repository import ProgressRepository
from services.dashboard_service import DashboardService
from services.leaderboard_service import LeaderboardService
from utils.arabic_text import display_arabic

APP_NAME = "Awrad"
APP_NAME_AR = "\u0623\u0648\u0631\u0627\u062f"


def resource_path(relative_path):
    """Resolve a resource relative to this source file."""
    return Path(__file__).resolve().parent / relative_path


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} | {display_arabic(APP_NAME_AR)}")
        self._app_icon = tk.PhotoImage(file=str(resource_path("assets/icons/logo.png")))
        self.iconphoto(True, self._app_icon)
        self.geometry("1100x800")
        self.current_user = None
        self.frame = None
        # Initialize stored data before showing the login screen.
        initialize_database()
        self.azkar_repository = AzkarRepository()
        self.azkar_repository.seed_catalog(ALL_ADHKAR, TASBIH)
        self.progress_repository = ProgressRepository()
        self.dashboard_service = DashboardService()
        self.leaderboard_service = LeaderboardService()
        self.progress = {}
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
        elif page in {"home", "adhkar", "tasbih", "leaderboard"}:
            if self.current_user is None:
                self.show("login")
                return
            data = self.dashboard_service.get_home_data(self.current_user)
            if page == "home":
                self.frame = HomeView(self, data=data, on_navigate=self.show)
            elif page == "adhkar":
                self.frame = self._adhkar_view(data)
            elif page == "tasbih":
                self.frame = self._adhkar_view(data, period="tasbih")
            else:
                self.frame = LeaderboardView(
                    self,
                    data=data,
                    leaderboard=self.leaderboard_service.get_standings(),
                    on_navigate=self.show,
                )
        else:
            raise ValueError(f"Unknown page: {page}")

        self.frame.pack(fill="both", expand=True)

    def _adhkar_view(self, data, period=None):
        sessions = {
            name: self.azkar_repository.get_session(name)
            for name in ("morning", "evening")
        }
        return AdhkarView(
            self,
            data=data,
            period=period,
            progress=self.progress,
            sessions=sessions,
            tasbeeh_items=self.azkar_repository.get_tasbeeh(),
            session_reward=data["morning_reward"],
            on_navigate=self.show,
            on_count=self._save_azkar_count,
            on_session_complete=self._complete_session,
            on_tasbih=self._record_tasbih,
        )

    def set_current_user(self, user):
        self.current_user = user
        self.progress = self.progress_repository.load(user["id"], self.azkar_repository)

    def _save_azkar_count(self, period, index, count):
        self.progress_repository.save_azkar_count(
            self.current_user["id"], period, index, count, self.azkar_repository
        )

    def _complete_session(self, period, points):
        self.progress_repository.complete_session(self.current_user["id"], period, points)
        self.progress[f"{period}_awarded"] = True

    def _record_tasbih(self, key, _points):
        self.progress_repository.record_tasbih(self.current_user["id"], key)

if __name__ == "__main__":
    App().mainloop()

# Daily Zikr

Daily Zikr is a desktop application for tracking morning and evening adhkar and daily tasbeeh. It includes account registration and login, saved daily progress, points, streaks, a dashboard, and a leaderboard.

## Requirements

- Python 3
- Tkinter (usually included with standard Python installations)
- Packages listed in `requirements.txt`

## Setup and launch

From the project directory, create and activate a virtual environment if desired, then install the dependencies and start the app:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

On macOS or Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

The application initializes the SQLite database at `database/morning_azkar.db` when it starts and inserts the adhkar and tasbeeh catalog from `views/azkar_data.py` if catalog entries are missing.

## Using the app

1. Create an account with a name, email, and password of at least eight characters, or sign in with an existing account.
2. The home screen shows today's points, streak, adhkar progress, tasbeeh count, and a short leaderboard.
3. Open the adhkar screen to count morning or evening recitations. Counts are saved as they change.
4. Completing an adhkar session awards its configured session points once for that user, period, and date. Tasbeeh recitations are also recorded and award points.
5. Open the leaderboard to view all-time and recent standings.

## Project structure

```text
main.py                     Application startup and screen navigation
controllers/                Connect view events to application actions
services/                   Authentication, dashboard, and leaderboard logic
repositories/               Database queries and persistence operations
database/
  connection.py             SQLite connection and schema initialization
  schema.sql                Tables, constraints, and indexes
  morning_azkar.db          Local application database, created at runtime
views/                      Tkinter screens and adhkar catalog data
utils/                      Input validation, password handling, Arabic text helpers
assets/icons/logo.png       Application icon
requirements.txt            Python package dependencies
```

## How the code is connected

- `main.py` initializes the database and repositories, then creates the login screen. It routes navigation between the home, adhkar, tasbeeh, and leaderboard screens.
- `views/login_view.py` and `views/register_view.py` collect account details. `controllers/auth_controller.py` forwards those actions to `services/auth_service.py`.
- `AuthService` validates registration details and hashes passwords using helpers in `utils/`. It uses `repositories/user_repository.py` for user records.
- `repositories/azkar_repository.py` loads the catalog into the database and reads items for the adhkar and tasbeeh screens.
- `repositories/progress_repository.py` saves recitation counts, session completions, points, and streak updates.
- `services/dashboard_service.py` and `services/leaderboard_service.py` query and assemble data for their respective views.

## Database

The app uses SQLite. `database/schema.sql` defines users, adhkar, daily progress, session completion, streaks, point transactions, and tasbeeh tables. `database/connection.py` opens connections and applies the schema at startup, including a small migration for older database layouts.

The database file contains account and activity data. Keep a backup before deleting or replacing `database/morning_azkar.db` if you want to preserve that data.

## Tests

There are currently no test cases in the project.

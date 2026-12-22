# Django Todo App

A local weekly planner built with Django and SQLite. Add a task, assign it to a day of the week, and choose a category such as Work, Study, or Personal. The home page groups tasks by day and lets you mark them complete or delete them.

## Run locally

Requires Python 3.10 or later. From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ToDoApp/manage.py migrate
$env:DJANGO_DEBUG = "1"
.\.venv\Scripts\python.exe ToDoApp/manage.py runserver
```

Open [the weekly planner](http://127.0.0.1:8000/). The first migration run creates the local SQLite database at `ToDoApp/db.sqlite3`. Keep that file if you want to retain your tasks. The page loads Bootstrap from a CDN for styling.

## Tests

```powershell
.\.venv\Scripts\python.exe ToDoApp/manage.py test tasks
```

The tests cover task creation, form validation, grouping by day, completion and deletion, and CSRF protection for task actions.

Originally built as a coursework project. The app is intended to run locally with a shared task list.

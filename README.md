# Project Tracker CLI

A command-line tool for managing users, projects and tasks.

## Setup

Requires Python 3.10+ and pipenv.

```bash
git clone https://github.com/YOUR-USERNAME/project-tracker.git
cd project-tracker
pipenv install --dev
```

## Commands

Start each command with `pipenv run python main.py`.

| Command | Example |
|---|---|
| Add a user | `add-user --name "Sam" --email "sam@example.com"` |
| List users | `list-users` |
| Add a project | `add-project --user "Sam" --title "Website" --due "20 Dec 2026"` |
| List or search projects | `list-projects --user "Sam" --search "web"` |
| Add a task | `add-task --project "Website" --title "Design" --contributor "Sam"` |
| Assign a user | `assign-task --project "Website" --title "Design" --user "Sam"` |
| Complete a task | `complete-task --project "Website" --title "Design"` |
| List tasks | `list-tasks --project "Website"` |

## Tests

```bash
pipenv run python -m pytest -v
```

## Structure

- `main.py`: command-line interface
- `tracker/models.py`: Person, User, Project, Task
- `tracker/storage.py`: JSON save and load
- `tracker/utils.py`: search helpers
- `data/tracker.json`: saved data
- `tests/`: pytest tests

## Packages

`rich` for tables, `python-dateutil` for dates, `pytest` for testing.
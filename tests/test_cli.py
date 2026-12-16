import sys

import pytest

import main
from tracker.storage import load_data

def run(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["main.py", *args])
    main.main()


def test_add_user_and_project(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    run(monkeypatch, "add-user", "--name", "Alex")
    run(monkeypatch, "add-project", "--user", "Alex", "--title", "CLI Tool")
    users, projects = load_data()
    assert projects[0].owner_id == users[0].id

def test_unknown_user_exits_with_error(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SystemExit):
        run(monkeypatch, "add-project", "--user", "Nobody", "--title", "X")


def test_edit_project(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    run(monkeypatch, "add-user", "--name", "Alex")
    run(monkeypatch, "add-project", "--user", "Alex", "--title", "Old")
    run(monkeypatch, "edit-project", "--project", "Old", "--new-title", "New")
    assert load_data()[1][0].title == "New"


def test_damaged_file_is_reported(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{")
    with pytest.raises(ValueError):
        load_data(path)


def test_complete_task_is_saved(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    run(monkeypatch, "add-user", "--name", "Alex")
    run(monkeypatch, "add-project", "--user", "Alex", "--title", "App")
    run(monkeypatch, "add-task", "--project", "App", "--title", "Code")
    run(monkeypatch, "complete-task", "--project", "App", "--title", "Code")
    assert load_data()[1][0].tasks[0].status == "done"

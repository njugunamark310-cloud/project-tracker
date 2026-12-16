import pytest

from tracker.models import User, Project, Task


def test_blank_name_is_rejected():
    with pytest.raises(ValueError):
        User(" ")

def test_complete_task():
    task = Task("Write code")
    task.complete()
    assert task.status == "done"

def test_project_round_trip():
    project = Project("CLI Tool", "u1", due_date="20 Dec 2026")
    project.add_task(Task("Write code", contributors=["Alex"]))
    copy = Project.from_dict(project.to_dict())
    assert copy.to_dict() == project.to_dict()


def test_invalid_status_is_rejected():
    with pytest.raises(ValueError):
        Task("Write code", status="finished")

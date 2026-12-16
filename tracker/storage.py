import json
import os

from tracker.models import User, Project

DATA_FILE = "data/tracker.json"


def load_data(path=DATA_FILE):
    if not os.path.exists(path):
        return [], []
    try:
        with open(path) as file:
            data = json.load(file)
        users = [User.from_dict(u) for u in data["users"]]
        projects = [Project.from_dict(p) for p in data["projects"]]
    except (json.JSONDecodeError, KeyError) as error:
        raise ValueError(f"Data file {path} is damaged: {error}")
    return users, projects   

def save_data(users, projects, path=DATA_FILE):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = {
        "users": [user.to_dict() for user in users],
        "projects": [project.to_dict() for project in projects],
    }
    with open(path, "w") as file:
        json.dump(data, file, indent=2)
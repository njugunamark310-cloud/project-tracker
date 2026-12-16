import uuid
from dateutil import parser
class Person:
    """Base class for anyone in the system."""

    def __init__(self, name, email=""):
        self.name = name
        self.email = email
class User(Person):
    """A person who owns projects."""

    def __init__(self, name, email="", user_id=None):
        super().__init__(name, email)
        self.id = user_id or uuid.uuid4().hex[:8]

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["email"], data["id"])    
    @property 
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string")
        self._name = value.strip()

class Titled:
    """Shared title validation for tasks and projects."""

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("Titke cannot be empty")
        self._title = value.strip()

        
class Task(Titled):
    """A piece of work inside a project."""

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in ("pending", "in-progress", "done"):
            raise ValueError("Status must be pending, in-progress or done")
        self._status = value

    def __init__(self, title, status="pending", contributors=None, task_id=None):
        self.title = title
        self.status = status
        self.contributors = contributors or []
        self.id = task_id or uuid.uuid4().hex[:8]

    def complete(self):
        self.status = "done"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "contributors": self.contributors,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["status"], data["contributors"], data["id"])
    
class Project(Titled):
    """A project owned by one user, holding many tasks."""

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        self._due_date = parser.parse(value).date().isoformat() if value else None

    def __init__(self, title, owner_id, description="", due_date=None,
                 tasks=None, project_id=None):
        self.title = title
        self.owner_id = owner_id
        self.description = description
        self.due_date = due_date
        self.tasks = tasks or []
        self.id = project_id or uuid.uuid4().hex[:8]

    def add_task(self, task):
        self.tasks.append(task)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "owner_id":self.owner_id,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            owner_id=data["owner_id"],
            description=data["description"],
            due_date=data["due_date"],
            tasks=[Task.from_dict(item) for item in data["tasks"]],
            project_id=data["id"],
        )
    

  
        


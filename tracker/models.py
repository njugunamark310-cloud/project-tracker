import uuid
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
        if not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value.strip()
        

class Person:
    """Base class for anyone in the system."""

    def __init__(self, name, email=""):
        self.name = name
        self.email = email

    @property 
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value.strip()
        

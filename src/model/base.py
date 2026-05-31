from datetime import datetime
from uuid import uuid4


class Entity:
    """Base class for persisted domain objects."""

    def __init__(self):
        self.id = uuid4().hex
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def touch(self):
        self.updated_at = datetime.now()

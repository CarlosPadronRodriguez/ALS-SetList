from model.base import Entity


class UserSetlist(Entity):
    """Setlist created by a user for a specific concert."""

    def __init__(self, concert_id: str, user_id: str, title: str, notes: str):
        super().__init__()
        self.concert_id = concert_id
        self.user_id = user_id
        self.title = title.strip()
        self.notes = notes.strip()

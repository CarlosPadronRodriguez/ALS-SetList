from model.base import Entity


class SetlistItem(Entity):
    """Ordered song entry inside a user-created setlist."""

    def __init__(self, user_setlist_id: str, song_id: str, position: int, section: str, notes: str):
        super().__init__()
        self.user_setlist_id = user_setlist_id
        self.song_id = song_id
        self.position = position
        self.section = section.strip()
        self.notes = notes.strip()

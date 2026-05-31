from model.base import Entity


class Song(Entity):
    """Song that can appear in setlists for an artist."""

    def __init__(self, title: str, artist_id: str, duration: str, album: str, owner_id: str | None = None):
        super().__init__()
        self.title = title.strip()
        self.artist_id = artist_id
        self.duration = duration.strip()
        self.album = album.strip()
        self.owner_id = owner_id

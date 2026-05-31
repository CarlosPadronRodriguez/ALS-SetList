from model.base import Entity


class Artist(Entity):
    """Musical artist or band with related concerts and songs."""

    def __init__(self, name: str, country: str, genre: str, description: str, owner_id: str | None = None):
        super().__init__()
        self.name = name.strip()
        self.country = country.strip()
        self.genre = genre.strip()
        self.description = description.strip()
        self.owner_id = owner_id

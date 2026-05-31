from model.base import Entity


class Venue(Entity):
    """Concert venue where one or more concerts can take place."""

    def __init__(self, name: str, city: str, country: str, capacity: int | None, owner_id: str | None = None):
        super().__init__()
        self.name = name.strip()
        self.city = city.strip()
        self.country = country.strip()
        self.capacity = capacity
        self.owner_id = owner_id

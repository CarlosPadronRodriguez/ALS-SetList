from datetime import date

from model.base import Entity


class Concert(Entity):
    """Concert linking one artist, one venue and user-created setlists."""

    def __init__(
        self,
        title: str,
        artist_id: str,
        venue_id: str,
        concert_date: date,
        tour: str,
        notes: str,
        owner_id: str | None = None,
    ):
        super().__init__()
        self.title = title.strip()
        self.artist_id = artist_id
        self.venue_id = venue_id
        self.concert_date = concert_date
        self.tour = tour.strip()
        self.notes = notes.strip()
        self.owner_id = owner_id

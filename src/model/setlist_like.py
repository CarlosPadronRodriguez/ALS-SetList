from model.base import Entity


class SetlistLike(Entity):
    """Like given by one user to one user-created setlist."""

    def __init__(self, user_setlist_id: str, user_id: str):
        super().__init__()
        self.user_setlist_id = user_setlist_id
        self.user_id = user_id

from flask_login import current_user


def is_owner(obj) -> bool:
    """Return True when the current user owns the object."""
    return (
        current_user.is_authenticated
        and (
            getattr(obj, "owner_id", None) == current_user.id
            or getattr(obj, "user_id", None) == current_user.id
        )
    )


def ensure_owner(obj, message: str):
    """Raise PermissionError when a logged user tries to modify another user's object."""
    if not is_owner(obj):
        raise PermissionError(message)


def is_admin() -> bool:
    """Return True when the current user can manage catalog data."""
    return (
        current_user.is_authenticated
        and bool(getattr(current_user, "is_admin", False))
    )


def ensure_admin(message: str = "Solo un administrador puede realizar esta operación."):
    """Raise PermissionError when a non-admin tries to manage catalog data."""
    if not is_admin():
        raise PermissionError(message)

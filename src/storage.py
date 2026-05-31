from __future__ import annotations

from flask import g
import redis
import sirope


def get_sirope():
    """Return a request-scoped Sirope connection."""
    if not hasattr(g, "sirope"):
        redis_client = redis.Redis(host="127.0.0.1", port=6379)
        g.sirope = sirope.Sirope(redis_client)
    return g.sirope


def all_of(cls):
    """Load every stored object of a class, sorted by creation date when present."""
    objects = list(get_sirope().load_all(cls))
    return sorted(objects, key=lambda item: getattr(item, "created_at", ""))


def find_by_id(cls, object_id: str):
    """Find one object by its stable application id."""
    if not object_id:
        return None

    return next((item for item in all_of(cls) if item.id == object_id), None)


def save(obj):
    """Persist an object and refresh its update timestamp."""
    if hasattr(obj, "touch"):
        obj.touch()
    get_sirope().save(obj)
    return obj


def delete(obj):
    """Delete an object stored by Sirope, tolerating different Sirope versions."""
    if obj is None:
        return

    srp = get_sirope()
    oid = getattr(obj, "__oid__", None)
    if oid is not None:
        srp.delete(oid)
        return

    srp.delete(obj)


def find_first(cls, predicate):
    """Return the first object matching predicate or None."""
    return next((item for item in all_of(cls) if predicate(item)), None)

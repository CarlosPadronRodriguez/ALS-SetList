from datetime import datetime


class FormError(ValueError):
    """Expected validation error shown to the user."""


def required(form, field: str, label: str) -> str:
    value = form.get(field, "").strip()
    if not value:
        raise FormError(f"El campo {label} es obligatorio.")
    return value


def optional(form, field: str) -> str:
    return form.get(field, "").strip()


def optional_int(form, field: str, label: str) -> int | None:
    value = form.get(field, "").strip()
    if not value:
        return None
    try:
        parsed = int(value)
    except ValueError as exc:
        raise FormError(f"El campo {label} debe ser numerico.") from exc
    if parsed < 0:
        raise FormError(f"El campo {label} no puede ser negativo.")
    return parsed


def required_int(form, field: str, label: str, min_value: int | None = None, max_value: int | None = None) -> int:
    value = required(form, field, label)
    try:
        parsed = int(value)
    except ValueError as exc:
        raise FormError(f"El campo {label} debe ser numerico.") from exc

    if min_value is not None and parsed < min_value:
        raise FormError(f"El campo {label} debe ser al menos {min_value}.")
    if max_value is not None and parsed > max_value:
        raise FormError(f"El campo {label} debe ser como maximo {max_value}.")
    return parsed


def required_date(form, field: str, label: str):
    value = required(form, field, label)
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise FormError(f"El campo {label} debe tener una fecha valida.") from exc

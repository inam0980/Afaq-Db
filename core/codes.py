"""Short internal codes for the lists the users keep (services, expense categories, departments)."""

from django.utils.text import slugify

CODE_LENGTH = 20


def unique_code(model, name: str, fallback: str = "item") -> str:
    """A code made from the English name, e.g. "Pest control" -> "pest-control", made unique with -2, -3 ..."""
    base = slugify(name)[:CODE_LENGTH].strip("-") or fallback
    code, n = base, 1
    while model._default_manager.filter(code=code).exists():
        n += 1
        suffix = f"-{n}"
        code = base[:CODE_LENGTH - len(suffix)].rstrip("-") + suffix
    return code

def slugify(value: str) -> str:
    """Convert text to a lowercase, hyphen-separated slug."""
    return value.lower().replace(" ", "-")

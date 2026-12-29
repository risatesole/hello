"""A tiny package that greets a user."""

__all__ = ["hello"]


def hello(name: str = "user") -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"

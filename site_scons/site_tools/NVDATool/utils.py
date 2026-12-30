"""AddonTemplate-compatible translation marker helper for buildVars.py."""


def _(message: str) -> str:
    """Mark a string for translation extraction without altering its value at build time."""
    return message

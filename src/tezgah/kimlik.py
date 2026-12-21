"""Short ids for specimens and runs."""

import uuid


def yeni() -> str:
    return uuid.uuid4().hex[:16]

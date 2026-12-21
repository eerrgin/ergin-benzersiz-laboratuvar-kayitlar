"""Find a specimen row by code."""


def bul(kayitlar: list[dict], kod: str) -> dict | None:
    for kayit in kayitlar:
        if kayit.get("kod") == kod:
            return kayit
    return None

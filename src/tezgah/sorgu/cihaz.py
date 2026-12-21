"""Runs that used one instrument."""


def kosular(kayitlar: list[dict], cihaz: str) -> list[dict]:
    return [k for k in kayitlar if k.get("cihaz") == cihaz]

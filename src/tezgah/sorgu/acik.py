"""Runs that are still open."""


def acik(kayitlar: list[dict]) -> list[dict]:
    return [k for k in kayitlar if k.get("durum") == "acik"]

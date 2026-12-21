"""Collect readings that share a run code."""


def seri(okumalar: list[dict], kosu: str) -> list[dict]:
    return [o for o in okumalar if o.get("kosu") == kosu]

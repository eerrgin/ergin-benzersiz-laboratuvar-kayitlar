"""Allowed specimen kinds."""

TURLER = ("kan", "idrar", "doku", "su", "toprak", "hava", "kultur")


def gecerli(tur: str) -> bool:
    return tur in TURLER

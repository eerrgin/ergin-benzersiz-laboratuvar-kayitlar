"""Instrument states."""

DURUMLAR = ("hazir", "mesgul", "bakim", "kapali")


def gecerli(durum: str) -> bool:
    return durum in DURUMLAR

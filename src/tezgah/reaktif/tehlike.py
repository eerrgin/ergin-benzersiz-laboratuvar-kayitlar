"""Hazard words kept on a lot card."""

SINIFLAR = ("yok", "yanici", "asindirici", "zehirli", "biyolojik")


def gecerli(sinif: str) -> bool:
    return sinif in SINIFLAR

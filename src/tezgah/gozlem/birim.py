"""Units accepted on the bench."""

BIRIMLER = ("mg/L", "g", "mL", "C", "pH", "uS/cm", "NTU", "adet")


def gecerli(birim: str) -> bool:
    return birim in BIRIMLER

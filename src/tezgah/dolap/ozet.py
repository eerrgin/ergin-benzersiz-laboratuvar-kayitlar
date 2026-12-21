"""Count notebook rows by a field."""


def say(kayitlar: list[dict], alan: str) -> dict[str, int]:
    toplam: dict[str, int] = {}
    for kayit in kayitlar:
        anahtar = str(kayit.get(alan, ""))
        toplam[anahtar] = toplam.get(anahtar, 0) + 1
    return toplam

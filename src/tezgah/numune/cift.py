"""Detect a repeated specimen code. First occurrence wins."""


def ciftler(kayitlar: list[dict]) -> list[str]:
    gorulen: set[str] = set()
    tekrar: list[str] = []
    for kayit in kayitlar:
        kod = str(kayit.get("kod", ""))
        if kod in gorulen and kod not in tekrar:
            tekrar.append(kod)
        gorulen.add(kod)
    return tekrar

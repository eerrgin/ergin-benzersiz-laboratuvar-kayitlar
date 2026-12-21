"""Group instruments by room."""


def grupla(kartlar: list[dict]) -> dict[str, list[str]]:
    odalar: dict[str, list[str]] = {}
    for kart in kartlar:
        odalar.setdefault(str(kart.get("oda", "")), []).append(str(kart.get("kod", "")))
    return odalar

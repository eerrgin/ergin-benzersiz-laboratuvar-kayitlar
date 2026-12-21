"""Keep the latest calibration per instrument."""


def son_kartlar(kartlar: list[dict]) -> dict[str, dict]:
    son: dict[str, dict] = {}
    for kart in kartlar:
        son[str(kart.get("cihaz", ""))] = kart
    return son

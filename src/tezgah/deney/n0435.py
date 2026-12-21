"""Deney notu 0435: kontrol / tartim."""


def not_0435(deger: float) -> str:
    """beklemede sinifi icin kisa etiket."""
    if deger < 0:
        return "eksi"
    if deger == 0:
        return "sifir"
    return "beklemede"

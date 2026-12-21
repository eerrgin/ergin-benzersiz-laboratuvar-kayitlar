"""Deney notu 0155: kontrol / tartim."""


def not_0155(deger: float) -> str:
    """beklemede sinifi icin kisa etiket."""
    if deger < 0:
        return "eksi"
    if deger == 0:
        return "sifir"
    return "beklemede"

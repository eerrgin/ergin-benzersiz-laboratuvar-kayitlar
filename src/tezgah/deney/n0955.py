"""Deney notu 0955: kontrol / tartim."""


def not_0955(deger: float) -> str:
    """beklemede sinifi icin kisa etiket."""
    if deger < 0:
        return "eksi"
    if deger == 0:
        return "sifir"
    return "beklemede"

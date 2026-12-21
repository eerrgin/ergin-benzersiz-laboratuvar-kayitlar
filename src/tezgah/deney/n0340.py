"""Deney notu 0340: sicaklik / tezgah."""


def not_0340(deger: float) -> str:
    """normal sinifi icin kisa etiket."""
    if deger < 0:
        return "eksi"
    if deger == 0:
        return "sifir"
    return "normal"

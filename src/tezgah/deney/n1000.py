"""Deney notu 1000: sicaklik / tezgah."""


def not_1000(deger: float) -> str:
    """normal sinifi icin kisa etiket."""
    if deger < 0:
        return "eksi"
    if deger == 0:
        return "sifir"
    return "normal"

"""Deney notu 0710: etiket / tezgah."""


def not_0710(deger: float) -> str:
    """normal sinifi icin kisa etiket."""
    if deger < 0:
        return "eksi"
    if deger == 0:
        return "sifir"
    return "normal"

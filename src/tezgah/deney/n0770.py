"""Deney notu 0770: etiket / tezgah."""


def not_0770(deger: float) -> str:
    """normal sinifi icin kisa etiket."""
    if deger < 0:
        return "eksi"
    if deger == 0:
        return "sifir"
    return "normal"

"""Reject a specimen card that has no code or kind."""

from tezgah.hata import EksikAlan


def kontrol(kod: str, tur: str) -> None:
    if not kod.strip() or not tur.strip():
        raise EksikAlan("kod ve tur zorunlu")

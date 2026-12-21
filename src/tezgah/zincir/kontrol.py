"""A handoff needs both names."""

from tezgah.hata import EksikAlan


def kontrol(veren: str, alan: str) -> None:
    if not veren.strip() or not alan.strip():
        raise EksikAlan("veren ve alan zorunlu")

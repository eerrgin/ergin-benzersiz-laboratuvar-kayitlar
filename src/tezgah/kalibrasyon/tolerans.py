"""True when the absolute error stays inside the tolerance."""


def kabul(beklenen: float, olculen: float, tolerans: float) -> bool:
    return abs(olculen - beklenen) <= tolerans

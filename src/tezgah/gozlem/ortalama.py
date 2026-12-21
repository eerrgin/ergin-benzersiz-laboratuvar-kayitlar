"""Mean of numeric values. Empty input returns None."""


def ortalama(degerler: list[float]) -> float | None:
    if not degerler:
        return None
    return sum(degerler) / len(degerler)

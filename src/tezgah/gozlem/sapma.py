"""Population standard deviation. Fewer than two points returns 0."""

def sapma(degerler: list[float]) -> float:
    if len(degerler) < 2:
        return 0.0
    ort = sum(degerler) / len(degerler)
    varyans = sum((x - ort) ** 2 for x in degerler) / len(degerler)
    return varyans ** 0.5

"""Two-point slope. Identical x values raise ZeroDivisionError."""


def egim(x1: float, y1: float, x2: float, y2: float) -> float:
    return (y2 - y1) / (x2 - x1)

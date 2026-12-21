"""Flag a value that sits outside a closed interval."""


def disarida(deger: float, alt: float, ust: float) -> bool:
    return deger < alt or deger > ust

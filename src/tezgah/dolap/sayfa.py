"""Split a notebook into pages of fixed length."""


def sayfala(kayitlar: list[dict], boy: int = 20) -> list[list[dict]]:
    if boy < 1:
        raise ValueError("boy en az 1")
    return [kayitlar[i:i + boy] for i in range(0, len(kayitlar), boy)]

"""Parse a comma separated label string."""


def ayir(metin: str) -> list[str]:
    return [parca.strip() for parca in metin.split(",") if parca.strip()]

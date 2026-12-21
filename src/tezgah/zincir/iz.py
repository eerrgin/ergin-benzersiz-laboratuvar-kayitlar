"""Order handoffs for one specimen by their stamp text."""


def iz(devirler: list[dict], numune: str) -> list[dict]:
    secilen = [d for d in devirler if d.get("numune") == numune]
    return sorted(secilen, key=lambda d: str(d.get("an", "")))

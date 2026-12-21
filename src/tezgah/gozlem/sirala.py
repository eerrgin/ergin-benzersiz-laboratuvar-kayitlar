"""Sort readings by their stamp."""


def sirala(okumalar: list[dict]) -> list[dict]:
    return sorted(okumalar, key=lambda o: str(o.get("an", "")))

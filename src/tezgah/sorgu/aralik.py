"""Rows whose stamp text falls inside a window."""


def aralik(kayitlar: list[dict], basla: str, bitis: str, alan: str = "an") -> list[dict]:
    return [k for k in kayitlar if basla <= str(k.get(alan, "")) <= bitis]

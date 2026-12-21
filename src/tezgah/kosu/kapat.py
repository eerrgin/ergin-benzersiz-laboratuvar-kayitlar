"""Close a run dict."""


def kapat(kosu: dict, bitti: str) -> dict:
    guncel = dict(kosu)
    guncel["durum"] = "kapali"
    guncel["bitti"] = bitti
    return guncel

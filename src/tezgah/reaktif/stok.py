"""Subtract a volume from a lot dict."""


def dus(lot: dict, ml: float) -> dict:
    guncel = dict(lot)
    guncel["kalan_ml"] = float(lot.get("kalan_ml", 0)) - ml
    return guncel

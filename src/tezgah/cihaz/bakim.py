"""Note that an instrument left the ready state."""


def bakima_al(kart: dict, neden: str) -> dict:
    guncel = dict(kart)
    guncel["durum"] = "bakim"
    guncel["neden"] = neden
    return guncel

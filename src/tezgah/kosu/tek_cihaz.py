"""True when an instrument already has an open run."""


def mesgul(kosular: list[dict], cihaz: str) -> bool:
    return any(k.get("cihaz") == cihaz and k.get("durum") == "acik" for k in kosular)

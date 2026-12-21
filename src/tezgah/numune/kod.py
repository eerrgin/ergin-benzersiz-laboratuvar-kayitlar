"""Build a specimen code from a prefix and a counter."""


def kod_uret(on_ek: str, sira: int) -> str:
    return f"{on_ek}-{sira:05d}"

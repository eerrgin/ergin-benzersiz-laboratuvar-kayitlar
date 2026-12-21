"""Method names used on this bench."""

YONTEMLER = ("gravimetrik", "spektro", "titrasyon", "kultur", "ph", "iletkenlik")


def gecerli(ad: str) -> bool:
    return ad in YONTEMLER

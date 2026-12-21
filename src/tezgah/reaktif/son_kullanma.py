"""Compare an expiry stamp with today, both as YYYY-MM-DD."""


def gecmis(son: str, bugun: str) -> bool:
    return son < bugun

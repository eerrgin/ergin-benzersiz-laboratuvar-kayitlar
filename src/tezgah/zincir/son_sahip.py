"""Person who last received the specimen."""


def son_sahip(devirler: list[dict]) -> str | None:
    if not devirler:
        return None
    return str(sorted(devirler, key=lambda d: str(d.get("an", "")))[-1].get("alan"))

"""One bench run."""

from dataclasses import dataclass, field


@dataclass
class Kosu:
    kod: str
    numune: str
    cihaz: str
    yontem: str
    basladi: str = ""
    bitti: str = ""
    durum: str = "acik"
    okumalar: list[dict] = field(default_factory=list)

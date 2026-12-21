"""A single reading."""

from dataclasses import dataclass


@dataclass
class Okuma:
    kosu: str
    birim: str
    deger: float
    an: str

    def satir(self) -> str:
        return f"{self.an} {self.deger} {self.birim}"

"""Specimen card."""

from dataclasses import dataclass, field


@dataclass
class Numune:
    kod: str
    tur: str
    alinan: str = ""
    notlar: str = ""
    etiketler: list[str] = field(default_factory=list)

    def ozet(self) -> str:
        return f"{self.kod} {self.tur}"

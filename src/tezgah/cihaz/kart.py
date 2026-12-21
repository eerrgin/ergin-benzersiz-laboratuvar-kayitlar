"""Instrument card."""

from dataclasses import dataclass


@dataclass
class Cihaz:
    kod: str
    ad: str
    oda: str = ""
    durum: str = "hazir"

    def hazir_mi(self) -> bool:
        return self.durum == "hazir"

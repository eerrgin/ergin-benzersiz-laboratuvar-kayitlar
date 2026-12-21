"""Reagent lot on the shelf."""

from dataclasses import dataclass


@dataclass
class Lot:
    kod: str
    ad: str
    son_kullanma: str
    kalan_ml: float = 0.0

    def bitti_mi(self) -> bool:
        return self.kalan_ml <= 0

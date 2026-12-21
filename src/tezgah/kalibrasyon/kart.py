"""Calibration against a known standard."""

from dataclasses import dataclass


@dataclass
class Kalibrasyon:
    cihaz: str
    standart: str
    beklenen: float
    olculen: float
    an: str

    def fark(self) -> float:
        return self.olculen - self.beklenen

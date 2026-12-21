"""Run states."""

DURUMLAR = ("acik", "olcum", "kapali", "iptal")


def kapatildi_mi(durum: str) -> bool:
    return durum in {"kapali", "iptal"}

"""Backup file name for a notebook."""

from pathlib import Path


def yedek_ad(yol: str, gun: str) -> str:
    p = Path(yol)
    return str(p.with_name(f"{p.stem}-{gun}{p.suffix}"))

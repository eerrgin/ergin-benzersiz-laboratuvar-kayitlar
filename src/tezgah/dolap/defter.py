"""Line-delimited JSON notebook."""

import json
from pathlib import Path


class Defter:
    def __init__(self, yol: str | Path) -> None:
        self.yol = Path(yol)
        self.yol.parent.mkdir(parents=True, exist_ok=True)

    def ekle(self, kayit: dict) -> None:
        satir = json.dumps(kayit, ensure_ascii=False, separators=(",", ":"))
        with self.yol.open("a", encoding="utf-8") as fh:
            fh.write(satir + "\n")

    def oku(self) -> list[dict]:
        if not self.yol.exists():
            return []
        satirlar = []
        for satir in self.yol.read_text(encoding="utf-8").splitlines():
            if satir:
                satirlar.append(json.loads(satir))
        return satirlar

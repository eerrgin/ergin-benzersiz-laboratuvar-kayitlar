"""Minutes between two UTC stamps of the form YYYY-mm-ddTHH:MM:SSZ."""

from datetime import datetime


def dakika(basla: str, bitis: str) -> int:
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    delta = datetime.strptime(bitis, fmt) - datetime.strptime(basla, fmt)
    return int(delta.total_seconds() // 60)

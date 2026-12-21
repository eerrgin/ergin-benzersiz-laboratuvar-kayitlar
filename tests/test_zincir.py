from tezgah.zincir.iz import iz
from tezgah.zincir.son_sahip import son_sahip


def test_iz():
    devirler = [
        {"numune": "N", "an": "2026-01-02T00:00:00Z", "alan": "b"},
        {"numune": "N", "an": "2026-01-01T00:00:00Z", "alan": "a"},
    ]
    assert iz(devirler, "N")[0]["alan"] == "a"
    assert son_sahip(devirler) == "b"

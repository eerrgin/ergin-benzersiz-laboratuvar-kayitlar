from tezgah.kosu.kapat import kapat


def test_kapat():
    assert kapat({"durum": "acik"}, "2026-01-01T00:00:00Z")["durum"] == "kapali"

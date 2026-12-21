from tezgah.sorgu.numune import bul
from tezgah.sorgu.acik import acik


def test_bul():
    rows = [{"kod": "A", "durum": "acik"}, {"kod": "B", "durum": "kapali"}]
    assert bul(rows, "B")["durum"] == "kapali"
    assert len(acik(rows)) == 1

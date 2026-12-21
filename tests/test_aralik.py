from tezgah.sorgu.aralik import aralik


def test_pencere():
    rows = [{"an": "2026-01-01"}, {"an": "2026-06-01"}]
    assert len(aralik(rows, "2026-01-01", "2026-02-01")) == 1

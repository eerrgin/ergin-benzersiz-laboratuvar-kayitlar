from tezgah.kosu.sure import dakika


def test_dakika():
    assert dakika("2026-01-01T00:00:00Z", "2026-01-01T01:30:00Z") == 90

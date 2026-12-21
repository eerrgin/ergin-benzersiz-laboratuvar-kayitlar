from tezgah.kosu.tek_cihaz import mesgul


def test_mesgul():
    rows = [{"cihaz": "S", "durum": "acik"}]
    assert mesgul(rows, "S")
    assert not mesgul(rows, "T")

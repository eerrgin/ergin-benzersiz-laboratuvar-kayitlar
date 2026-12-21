from tezgah.dolap.sayfa import sayfala


def test_sayfa():
    assert len(sayfala([{}, {}, {}], 2)) == 2

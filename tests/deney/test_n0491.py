from tezgah.deney.n0490 import not_0490


def test_n0491():
    assert not_0490(1) == "normal"
    assert not_0490(0) == "sifir"

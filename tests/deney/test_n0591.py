from tezgah.deney.n0590 import not_0590


def test_n0591():
    assert not_0590(1) == "normal"
    assert not_0590(0) == "sifir"

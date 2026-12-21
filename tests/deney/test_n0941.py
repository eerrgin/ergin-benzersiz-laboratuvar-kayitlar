from tezgah.deney.n0940 import not_0940


def test_n0941():
    assert not_0940(1) == "normal"
    assert not_0940(0) == "sifir"

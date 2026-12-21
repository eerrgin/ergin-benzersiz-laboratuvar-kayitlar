from tezgah.deney.n0610 import not_0610


def test_n0611():
    assert not_0610(1) == "normal"
    assert not_0610(0) == "sifir"

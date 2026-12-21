from tezgah.deney.n0920 import not_0920


def test_n0921():
    assert not_0920(1) == "normal"
    assert not_0920(0) == "sifir"

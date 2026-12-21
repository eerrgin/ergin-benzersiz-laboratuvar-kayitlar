from tezgah.deney.n0030 import not_0030


def test_n0031():
    assert not_0030(1) == "normal"
    assert not_0030(0) == "sifir"

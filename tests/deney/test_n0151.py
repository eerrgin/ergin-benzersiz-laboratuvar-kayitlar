from tezgah.deney.n0150 import not_0150


def test_n0151():
    assert not_0150(1) == "normal"
    assert not_0150(0) == "sifir"

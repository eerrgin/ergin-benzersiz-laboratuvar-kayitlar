from tezgah.deney.n0090 import not_0090


def test_n0091():
    assert not_0090(1) == "normal"
    assert not_0090(0) == "sifir"

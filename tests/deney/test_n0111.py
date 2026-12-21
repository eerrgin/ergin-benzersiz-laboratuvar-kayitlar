from tezgah.deney.n0110 import not_0110


def test_n0111():
    assert not_0110(1) == "normal"
    assert not_0110(0) == "sifir"

from tezgah.deney.n0100 import not_0100


def test_n0101():
    assert not_0100(1) == "normal"
    assert not_0100(0) == "sifir"

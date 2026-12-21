from tezgah.deney.n0800 import not_0800


def test_n0801():
    assert not_0800(1) == "normal"
    assert not_0800(0) == "sifir"

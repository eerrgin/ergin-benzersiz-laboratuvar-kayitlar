from tezgah.deney.n0250 import not_0250


def test_n0251():
    assert not_0250(1) == "normal"
    assert not_0250(0) == "sifir"

from tezgah.deney.n0360 import not_0360


def test_n0361():
    assert not_0360(1) == "normal"
    assert not_0360(0) == "sifir"

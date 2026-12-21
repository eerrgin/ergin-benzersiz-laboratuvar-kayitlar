from tezgah.deney.n0650 import not_0650


def test_n0651():
    assert not_0650(1) == "normal"
    assert not_0650(0) == "sifir"

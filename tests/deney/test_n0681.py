from tezgah.deney.n0680 import not_0680


def test_n0681():
    assert not_0680(1) == "normal"
    assert not_0680(0) == "sifir"

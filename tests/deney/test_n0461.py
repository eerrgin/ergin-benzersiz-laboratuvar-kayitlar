from tezgah.deney.n0460 import not_0460


def test_n0461():
    assert not_0460(1) == "normal"
    assert not_0460(0) == "sifir"

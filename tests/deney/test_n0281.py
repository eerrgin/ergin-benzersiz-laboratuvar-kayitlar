from tezgah.deney.n0280 import not_0280


def test_n0281():
    assert not_0280(1) == "normal"
    assert not_0280(0) == "sifir"

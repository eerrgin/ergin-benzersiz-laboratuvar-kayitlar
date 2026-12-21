from tezgah.deney.n0600 import not_0600


def test_n0601():
    assert not_0600(1) == "normal"
    assert not_0600(0) == "sifir"

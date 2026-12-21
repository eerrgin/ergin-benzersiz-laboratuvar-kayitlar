from tezgah.deney.n0510 import not_0510


def test_n0511():
    assert not_0510(1) == "normal"
    assert not_0510(0) == "sifir"

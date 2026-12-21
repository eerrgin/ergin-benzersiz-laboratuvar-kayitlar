from tezgah.deney.n0245 import not_0245


def test_n0246():
    assert not_0245(1) == "beklemede"
    assert not_0245(0) == "sifir"

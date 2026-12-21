from tezgah.deney.n0125 import not_0125


def test_n0126():
    assert not_0125(1) == "beklemede"
    assert not_0125(0) == "sifir"

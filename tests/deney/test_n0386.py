from tezgah.deney.n0385 import not_0385


def test_n0386():
    assert not_0385(1) == "beklemede"
    assert not_0385(0) == "sifir"

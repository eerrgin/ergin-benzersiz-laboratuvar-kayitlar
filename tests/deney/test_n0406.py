from tezgah.deney.n0405 import not_0405


def test_n0406():
    assert not_0405(1) == "beklemede"
    assert not_0405(0) == "sifir"

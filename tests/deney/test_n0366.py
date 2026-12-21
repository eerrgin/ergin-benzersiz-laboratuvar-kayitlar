from tezgah.deney.n0365 import not_0365


def test_n0366():
    assert not_0365(1) == "beklemede"
    assert not_0365(0) == "sifir"

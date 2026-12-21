from tezgah.deney.n0725 import not_0725


def test_n0726():
    assert not_0725(1) == "beklemede"
    assert not_0725(0) == "sifir"

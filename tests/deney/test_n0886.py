from tezgah.deney.n0885 import not_0885


def test_n0886():
    assert not_0885(1) == "beklemede"
    assert not_0885(0) == "sifir"

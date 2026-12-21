from tezgah.deney.n0415 import not_0415


def test_n0416():
    assert not_0415(1) == "beklemede"
    assert not_0415(0) == "sifir"

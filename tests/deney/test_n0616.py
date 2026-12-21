from tezgah.deney.n0615 import not_0615


def test_n0616():
    assert not_0615(1) == "beklemede"
    assert not_0615(0) == "sifir"

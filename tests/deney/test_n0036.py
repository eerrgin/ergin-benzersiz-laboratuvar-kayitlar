from tezgah.deney.n0035 import not_0035


def test_n0036():
    assert not_0035(1) == "beklemede"
    assert not_0035(0) == "sifir"

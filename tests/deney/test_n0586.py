from tezgah.deney.n0585 import not_0585


def test_n0586():
    assert not_0585(1) == "beklemede"
    assert not_0585(0) == "sifir"

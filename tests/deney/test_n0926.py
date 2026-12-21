from tezgah.deney.n0925 import not_0925


def test_n0926():
    assert not_0925(1) == "beklemede"
    assert not_0925(0) == "sifir"

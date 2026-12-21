from tezgah.deney.n0005 import not_0005


def test_n0006():
    assert not_0005(1) == "beklemede"
    assert not_0005(0) == "sifir"

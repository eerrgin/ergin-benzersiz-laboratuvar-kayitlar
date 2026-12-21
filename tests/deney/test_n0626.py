from tezgah.deney.n0625 import not_0625


def test_n0626():
    assert not_0625(1) == "beklemede"
    assert not_0625(0) == "sifir"

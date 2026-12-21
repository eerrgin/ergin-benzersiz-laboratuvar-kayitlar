from tezgah.deney.n0905 import not_0905


def test_n0906():
    assert not_0905(1) == "beklemede"
    assert not_0905(0) == "sifir"

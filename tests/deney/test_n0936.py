from tezgah.deney.n0935 import not_0935


def test_n0936():
    assert not_0935(1) == "beklemede"
    assert not_0935(0) == "sifir"

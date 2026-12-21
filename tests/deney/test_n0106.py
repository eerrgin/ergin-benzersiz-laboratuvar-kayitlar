from tezgah.deney.n0105 import not_0105


def test_n0106():
    assert not_0105(1) == "beklemede"
    assert not_0105(0) == "sifir"

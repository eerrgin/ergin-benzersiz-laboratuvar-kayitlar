from tezgah.deney.n0635 import not_0635


def test_n0636():
    assert not_0635(1) == "beklemede"
    assert not_0635(0) == "sifir"

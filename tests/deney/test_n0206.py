from tezgah.deney.n0205 import not_0205


def test_n0206():
    assert not_0205(1) == "beklemede"
    assert not_0205(0) == "sifir"

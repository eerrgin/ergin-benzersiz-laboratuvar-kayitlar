from tezgah.deney.n0865 import not_0865


def test_n0866():
    assert not_0865(1) == "beklemede"
    assert not_0865(0) == "sifir"

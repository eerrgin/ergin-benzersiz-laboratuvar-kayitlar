from tezgah.deney.n0215 import not_0215


def test_n0216():
    assert not_0215(1) == "beklemede"
    assert not_0215(0) == "sifir"

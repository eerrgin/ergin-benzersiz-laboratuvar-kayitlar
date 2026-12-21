from tezgah.deney.n0755 import not_0755


def test_n0756():
    assert not_0755(1) == "beklemede"
    assert not_0755(0) == "sifir"

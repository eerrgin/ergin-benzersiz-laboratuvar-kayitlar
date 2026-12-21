from tezgah.deney.n0665 import not_0665


def test_n0666():
    assert not_0665(1) == "beklemede"
    assert not_0665(0) == "sifir"

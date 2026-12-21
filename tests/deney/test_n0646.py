from tezgah.deney.n0645 import not_0645


def test_n0646():
    assert not_0645(1) == "beklemede"
    assert not_0645(0) == "sifir"

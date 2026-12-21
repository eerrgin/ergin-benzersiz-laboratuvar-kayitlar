from tezgah.deney.n0605 import not_0605


def test_n0606():
    assert not_0605(1) == "beklemede"
    assert not_0605(0) == "sifir"

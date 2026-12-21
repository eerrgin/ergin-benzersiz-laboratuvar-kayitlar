from tezgah.deney.n0835 import not_0835


def test_n0836():
    assert not_0835(1) == "beklemede"
    assert not_0835(0) == "sifir"

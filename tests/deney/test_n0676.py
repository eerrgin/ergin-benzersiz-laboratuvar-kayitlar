from tezgah.deney.n0675 import not_0675


def test_n0676():
    assert not_0675(1) == "beklemede"
    assert not_0675(0) == "sifir"

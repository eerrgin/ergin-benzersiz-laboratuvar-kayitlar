from tezgah.deney.n0945 import not_0945


def test_n0946():
    assert not_0945(1) == "beklemede"
    assert not_0945(0) == "sifir"

from tezgah.deney.n0255 import not_0255


def test_n0256():
    assert not_0255(1) == "beklemede"
    assert not_0255(0) == "sifir"

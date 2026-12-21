from tezgah.deney.n0020 import not_0020


def test_n0021():
    assert not_0020(1) == "normal"
    assert not_0020(0) == "sifir"

from tezgah.deney.n0010 import not_0010


def test_n0011():
    assert not_0010(1) == "normal"
    assert not_0010(0) == "sifir"

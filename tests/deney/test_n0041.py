from tezgah.deney.n0040 import not_0040


def test_n0041():
    assert not_0040(1) == "normal"
    assert not_0040(0) == "sifir"

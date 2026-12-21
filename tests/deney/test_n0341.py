from tezgah.deney.n0340 import not_0340


def test_n0341():
    assert not_0340(1) == "normal"
    assert not_0340(0) == "sifir"

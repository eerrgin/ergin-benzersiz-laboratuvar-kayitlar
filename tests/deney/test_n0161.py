from tezgah.deney.n0160 import not_0160


def test_n0161():
    assert not_0160(1) == "normal"
    assert not_0160(0) == "sifir"

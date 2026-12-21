from tezgah.deney.n0420 import not_0420


def test_n0421():
    assert not_0420(1) == "normal"
    assert not_0420(0) == "sifir"

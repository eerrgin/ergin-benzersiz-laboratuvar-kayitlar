from tezgah.deney.n0380 import not_0380


def test_n0381():
    assert not_0380(1) == "normal"
    assert not_0380(0) == "sifir"

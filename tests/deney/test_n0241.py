from tezgah.deney.n0240 import not_0240


def test_n0241():
    assert not_0240(1) == "normal"
    assert not_0240(0) == "sifir"

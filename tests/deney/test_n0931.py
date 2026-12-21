from tezgah.deney.n0930 import not_0930


def test_n0931():
    assert not_0930(1) == "normal"
    assert not_0930(0) == "sifir"

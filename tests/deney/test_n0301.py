from tezgah.deney.n0300 import not_0300


def test_n0301():
    assert not_0300(1) == "normal"
    assert not_0300(0) == "sifir"

from tezgah.deney.n0990 import not_0990


def test_n0991():
    assert not_0990(1) == "normal"
    assert not_0990(0) == "sifir"

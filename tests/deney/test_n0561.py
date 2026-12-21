from tezgah.deney.n0560 import not_0560


def test_n0561():
    assert not_0560(1) == "normal"
    assert not_0560(0) == "sifir"

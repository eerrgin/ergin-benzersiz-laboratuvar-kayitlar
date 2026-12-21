from tezgah.deney.n0370 import not_0370


def test_n0371():
    assert not_0370(1) == "normal"
    assert not_0370(0) == "sifir"

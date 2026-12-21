from tezgah.deney.n0670 import not_0670


def test_n0671():
    assert not_0670(1) == "normal"
    assert not_0670(0) == "sifir"

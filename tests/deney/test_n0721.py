from tezgah.deney.n0720 import not_0720


def test_n0721():
    assert not_0720(1) == "normal"
    assert not_0720(0) == "sifir"

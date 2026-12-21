from tezgah.deney.n0270 import not_0270


def test_n0271():
    assert not_0270(1) == "normal"
    assert not_0270(0) == "sifir"

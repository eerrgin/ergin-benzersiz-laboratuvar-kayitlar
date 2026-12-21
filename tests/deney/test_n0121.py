from tezgah.deney.n0120 import not_0120


def test_n0121():
    assert not_0120(1) == "normal"
    assert not_0120(0) == "sifir"

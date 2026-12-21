from tezgah.deney.n0170 import not_0170


def test_n0171():
    assert not_0170(1) == "normal"
    assert not_0170(0) == "sifir"

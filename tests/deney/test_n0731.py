from tezgah.deney.n0730 import not_0730


def test_n0731():
    assert not_0730(1) == "normal"
    assert not_0730(0) == "sifir"

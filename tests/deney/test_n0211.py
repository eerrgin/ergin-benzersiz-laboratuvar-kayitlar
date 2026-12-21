from tezgah.deney.n0210 import not_0210


def test_n0211():
    assert not_0210(1) == "normal"
    assert not_0210(0) == "sifir"

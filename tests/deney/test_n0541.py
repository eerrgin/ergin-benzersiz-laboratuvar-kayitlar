from tezgah.deney.n0540 import not_0540


def test_n0541():
    assert not_0540(1) == "normal"
    assert not_0540(0) == "sifir"

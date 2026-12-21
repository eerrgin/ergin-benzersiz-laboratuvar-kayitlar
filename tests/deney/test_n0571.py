from tezgah.deney.n0570 import not_0570


def test_n0571():
    assert not_0570(1) == "normal"
    assert not_0570(0) == "sifir"

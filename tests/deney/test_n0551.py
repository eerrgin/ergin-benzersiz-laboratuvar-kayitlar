from tezgah.deney.n0550 import not_0550


def test_n0551():
    assert not_0550(1) == "normal"
    assert not_0550(0) == "sifir"

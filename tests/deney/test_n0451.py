from tezgah.deney.n0450 import not_0450


def test_n0451():
    assert not_0450(1) == "normal"
    assert not_0450(0) == "sifir"

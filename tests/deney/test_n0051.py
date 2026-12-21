from tezgah.deney.n0050 import not_0050


def test_n0051():
    assert not_0050(1) == "normal"
    assert not_0050(0) == "sifir"

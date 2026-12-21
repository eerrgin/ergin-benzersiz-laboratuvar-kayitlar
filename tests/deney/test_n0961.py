from tezgah.deney.n0960 import not_0960


def test_n0961():
    assert not_0960(1) == "normal"
    assert not_0960(0) == "sifir"

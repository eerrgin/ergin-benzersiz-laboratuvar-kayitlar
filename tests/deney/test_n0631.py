from tezgah.deney.n0630 import not_0630


def test_n0631():
    assert not_0630(1) == "normal"
    assert not_0630(0) == "sifir"

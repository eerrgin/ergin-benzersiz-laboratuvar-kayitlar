from tezgah.deney.n0230 import not_0230


def test_n0231():
    assert not_0230(1) == "normal"
    assert not_0230(0) == "sifir"

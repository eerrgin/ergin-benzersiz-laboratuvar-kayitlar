from tezgah.deney.n0780 import not_0780


def test_n0781():
    assert not_0780(1) == "normal"
    assert not_0780(0) == "sifir"

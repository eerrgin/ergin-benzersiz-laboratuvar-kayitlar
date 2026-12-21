from tezgah.deney.n0390 import not_0390


def test_n0391():
    assert not_0390(1) == "normal"
    assert not_0390(0) == "sifir"

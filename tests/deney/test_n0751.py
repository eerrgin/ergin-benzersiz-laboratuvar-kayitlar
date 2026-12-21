from tezgah.deney.n0750 import not_0750


def test_n0751():
    assert not_0750(1) == "normal"
    assert not_0750(0) == "sifir"

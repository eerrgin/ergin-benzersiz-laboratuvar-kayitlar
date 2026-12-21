from tezgah.deney.n0180 import not_0180


def test_n0181():
    assert not_0180(1) == "normal"
    assert not_0180(0) == "sifir"

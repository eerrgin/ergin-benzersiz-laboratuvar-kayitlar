from tezgah.deney.n0015 import not_0015


def test_n0016():
    assert not_0015(1) == "beklemede"
    assert not_0015(0) == "sifir"

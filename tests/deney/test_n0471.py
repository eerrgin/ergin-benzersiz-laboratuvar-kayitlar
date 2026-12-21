from tezgah.deney.n0470 import not_0470


def test_n0471():
    assert not_0470(1) == "normal"
    assert not_0470(0) == "sifir"

from tezgah.deney.n0530 import not_0530


def test_n0531():
    assert not_0530(1) == "normal"
    assert not_0530(0) == "sifir"

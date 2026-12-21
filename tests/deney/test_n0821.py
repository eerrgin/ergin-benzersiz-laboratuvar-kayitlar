from tezgah.deney.n0820 import not_0820


def test_n0821():
    assert not_0820(1) == "normal"
    assert not_0820(0) == "sifir"

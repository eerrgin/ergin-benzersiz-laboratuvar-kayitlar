from tezgah.deney.n0430 import not_0430


def test_n0431():
    assert not_0430(1) == "normal"
    assert not_0430(0) == "sifir"

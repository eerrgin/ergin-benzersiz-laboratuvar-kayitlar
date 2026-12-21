from tezgah.deney.n0980 import not_0980


def test_n0981():
    assert not_0980(1) == "normal"
    assert not_0980(0) == "sifir"

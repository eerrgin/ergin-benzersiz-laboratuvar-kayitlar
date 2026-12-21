from tezgah.deney.n0760 import not_0760


def test_n0761():
    assert not_0760(1) == "normal"
    assert not_0760(0) == "sifir"

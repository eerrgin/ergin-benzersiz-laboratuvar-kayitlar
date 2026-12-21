from tezgah.deney.n0910 import not_0910


def test_n0911():
    assert not_0910(1) == "normal"
    assert not_0910(0) == "sifir"

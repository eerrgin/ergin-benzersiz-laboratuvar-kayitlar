from tezgah.deney.n0770 import not_0770


def test_n0771():
    assert not_0770(1) == "normal"
    assert not_0770(0) == "sifir"

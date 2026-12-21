from tezgah.deney.n0400 import not_0400


def test_n0401():
    assert not_0400(1) == "normal"
    assert not_0400(0) == "sifir"

from tezgah.deney.n0840 import not_0840


def test_n0841():
    assert not_0840(1) == "normal"
    assert not_0840(0) == "sifir"

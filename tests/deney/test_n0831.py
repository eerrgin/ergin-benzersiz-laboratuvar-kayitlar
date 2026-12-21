from tezgah.deney.n0830 import not_0830


def test_n0831():
    assert not_0830(1) == "normal"
    assert not_0830(0) == "sifir"

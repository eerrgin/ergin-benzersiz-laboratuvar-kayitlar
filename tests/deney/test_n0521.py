from tezgah.deney.n0520 import not_0520


def test_n0521():
    assert not_0520(1) == "normal"
    assert not_0520(0) == "sifir"

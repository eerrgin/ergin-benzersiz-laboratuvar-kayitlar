from tezgah.deney.n0080 import not_0080


def test_n0081():
    assert not_0080(1) == "normal"
    assert not_0080(0) == "sifir"

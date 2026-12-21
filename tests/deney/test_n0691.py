from tezgah.deney.n0690 import not_0690


def test_n0691():
    assert not_0690(1) == "normal"
    assert not_0690(0) == "sifir"

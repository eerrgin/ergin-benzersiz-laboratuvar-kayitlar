from tezgah.deney.n0060 import not_0060


def test_n0061():
    assert not_0060(1) == "normal"
    assert not_0060(0) == "sifir"

from tezgah.deney.n0320 import not_0320


def test_n0321():
    assert not_0320(1) == "normal"
    assert not_0320(0) == "sifir"

from tezgah.deney.n0140 import not_0140


def test_n0141():
    assert not_0140(1) == "normal"
    assert not_0140(0) == "sifir"

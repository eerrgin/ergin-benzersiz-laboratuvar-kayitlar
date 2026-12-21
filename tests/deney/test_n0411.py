from tezgah.deney.n0410 import not_0410


def test_n0411():
    assert not_0410(1) == "normal"
    assert not_0410(0) == "sifir"

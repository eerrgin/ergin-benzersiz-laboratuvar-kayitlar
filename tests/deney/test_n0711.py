from tezgah.deney.n0710 import not_0710


def test_n0711():
    assert not_0710(1) == "normal"
    assert not_0710(0) == "sifir"

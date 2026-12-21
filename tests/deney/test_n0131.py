from tezgah.deney.n0130 import not_0130


def test_n0131():
    assert not_0130(1) == "normal"
    assert not_0130(0) == "sifir"

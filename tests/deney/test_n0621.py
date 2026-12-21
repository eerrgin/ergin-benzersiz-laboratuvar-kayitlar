from tezgah.deney.n0620 import not_0620


def test_n0621():
    assert not_0620(1) == "normal"
    assert not_0620(0) == "sifir"

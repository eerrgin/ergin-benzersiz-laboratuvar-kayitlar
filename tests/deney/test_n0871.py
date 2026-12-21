from tezgah.deney.n0870 import not_0870


def test_n0871():
    assert not_0870(1) == "normal"
    assert not_0870(0) == "sifir"

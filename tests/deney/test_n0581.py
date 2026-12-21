from tezgah.deney.n0580 import not_0580


def test_n0581():
    assert not_0580(1) == "normal"
    assert not_0580(0) == "sifir"

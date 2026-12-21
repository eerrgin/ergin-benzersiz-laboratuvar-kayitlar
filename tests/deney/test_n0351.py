from tezgah.deney.n0350 import not_0350


def test_n0351():
    assert not_0350(1) == "normal"
    assert not_0350(0) == "sifir"

from tezgah.deney.n0000 import not_0000


def test_n0001():
    assert not_0000(1) == "normal"
    assert not_0000(0) == "sifir"

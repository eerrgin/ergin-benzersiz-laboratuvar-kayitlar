from tezgah.deney.n0200 import not_0200


def test_n0201():
    assert not_0200(1) == "normal"
    assert not_0200(0) == "sifir"

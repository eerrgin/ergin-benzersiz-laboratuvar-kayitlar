from tezgah.deney.n0860 import not_0860


def test_n0861():
    assert not_0860(1) == "normal"
    assert not_0860(0) == "sifir"

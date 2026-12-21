from tezgah.deney.n0880 import not_0880


def test_n0881():
    assert not_0880(1) == "normal"
    assert not_0880(0) == "sifir"

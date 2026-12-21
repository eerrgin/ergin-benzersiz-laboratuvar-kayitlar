from tezgah.deney.n0260 import not_0260


def test_n0261():
    assert not_0260(1) == "normal"
    assert not_0260(0) == "sifir"

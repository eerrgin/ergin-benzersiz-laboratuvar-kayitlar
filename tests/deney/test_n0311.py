from tezgah.deney.n0310 import not_0310


def test_n0311():
    assert not_0310(1) == "normal"
    assert not_0310(0) == "sifir"

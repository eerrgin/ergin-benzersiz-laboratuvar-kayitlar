from tezgah.deney.n0810 import not_0810


def test_n0811():
    assert not_0810(1) == "normal"
    assert not_0810(0) == "sifir"

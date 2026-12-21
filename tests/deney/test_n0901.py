from tezgah.deney.n0900 import not_0900


def test_n0901():
    assert not_0900(1) == "normal"
    assert not_0900(0) == "sifir"

from tezgah.deney.n0440 import not_0440


def test_n0441():
    assert not_0440(1) == "normal"
    assert not_0440(0) == "sifir"

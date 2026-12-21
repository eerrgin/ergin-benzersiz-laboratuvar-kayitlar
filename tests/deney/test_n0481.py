from tezgah.deney.n0480 import not_0480


def test_n0481():
    assert not_0480(1) == "normal"
    assert not_0480(0) == "sifir"

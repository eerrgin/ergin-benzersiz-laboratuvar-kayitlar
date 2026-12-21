from tezgah.deney.n0190 import not_0190


def test_n0191():
    assert not_0190(1) == "normal"
    assert not_0190(0) == "sifir"
